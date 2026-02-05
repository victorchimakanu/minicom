/**
 * Interactive Dot Grid Background
 * Vanilla JS port of the InteractiveHero canvas from the design reference.
 * Usage: initDotGrid('canvas-element-id')
 */
(function () {
  'use strict';

  window.initDotGrid = function (canvasId) {
    var canvas = document.getElementById(canvasId);
    if (!canvas) return;

    var ctx = canvas.getContext('2d');
    var animationFrameId = null;

    // ---- Configuration ----
    var DOT_SPACING = 25;
    var BASE_OPACITY_MIN = 0.40;
    var BASE_OPACITY_MAX = 0.50;
    var BASE_RADIUS = 1;
    var INTERACTION_RADIUS = 150;
    var INTERACTION_RADIUS_SQ = INTERACTION_RADIUS * INTERACTION_RADIUS;
    var OPACITY_BOOST = 0.6;
    var RADIUS_BOOST = 2.5;
    var GRID_CELL_SIZE = Math.max(50, Math.floor(INTERACTION_RADIUS / 1.5));

    // ---- State ----
    var dots = [];
    var grid = {};
    var canvasWidth = 0;
    var canvasHeight = 0;
    var mouseX = null;
    var mouseY = null;

    // ---- Dot creation ----
    function createDots() {
      if (canvasWidth === 0 || canvasHeight === 0) return;

      dots = [];
      grid = {};
      var cols = Math.ceil(canvasWidth / DOT_SPACING);
      var rows = Math.ceil(canvasHeight / DOT_SPACING);

      for (var i = 0; i < cols; i++) {
        for (var j = 0; j < rows; j++) {
          var x = i * DOT_SPACING + DOT_SPACING / 2;
          var y = j * DOT_SPACING + DOT_SPACING / 2;
          var cellX = Math.floor(x / GRID_CELL_SIZE);
          var cellY = Math.floor(y / GRID_CELL_SIZE);
          var cellKey = cellX + '_' + cellY;

          if (!grid[cellKey]) grid[cellKey] = [];

          var dotIndex = dots.length;
          grid[cellKey].push(dotIndex);

          var baseOpacity = Math.random() * (BASE_OPACITY_MAX - BASE_OPACITY_MIN) + BASE_OPACITY_MIN;
          dots.push({
            x: x,
            y: y,
            targetOpacity: baseOpacity,
            currentOpacity: baseOpacity,
            opacitySpeed: (Math.random() * 0.005) + 0.002,
            baseRadius: BASE_RADIUS,
            currentRadius: BASE_RADIUS
          });
        }
      }
    }

    // ---- Resize handler ----
    function handleResize() {
      var container = canvas.parentElement;
      var w = container ? container.clientWidth : window.innerWidth;
      var h = container ? container.clientHeight : window.innerHeight;

      if (canvas.width !== w || canvas.height !== h || canvasWidth !== w || canvasHeight !== h) {
        canvas.width = w;
        canvas.height = h;
        canvasWidth = w;
        canvasHeight = h;
        createDots();
      }
    }

    // ---- Mouse tracking ----
    function onMouseMove(event) {
      var rect = canvas.getBoundingClientRect();
      mouseX = event.clientX - rect.left;
      mouseY = event.clientY - rect.top;
    }

    function onMouseLeave() {
      mouseX = null;
      mouseY = null;
    }

    // ---- Animation loop ----
    function animate() {
      if (!ctx || canvasWidth === 0 || canvasHeight === 0) {
        animationFrameId = requestAnimationFrame(animate);
        return;
      }

      ctx.clearRect(0, 0, canvasWidth, canvasHeight);

      // Find dots near mouse using spatial grid
      var activeDots = {};
      if (mouseX !== null && mouseY !== null) {
        var mouseCellX = Math.floor(mouseX / GRID_CELL_SIZE);
        var mouseCellY = Math.floor(mouseY / GRID_CELL_SIZE);
        var searchRadius = Math.ceil(INTERACTION_RADIUS / GRID_CELL_SIZE);

        for (var ci = -searchRadius; ci <= searchRadius; ci++) {
          for (var cj = -searchRadius; cj <= searchRadius; cj++) {
            var cellKey = (mouseCellX + ci) + '_' + (mouseCellY + cj);
            if (grid[cellKey]) {
              for (var k = 0; k < grid[cellKey].length; k++) {
                activeDots[grid[cellKey][k]] = true;
              }
            }
          }
        }
      }

      for (var i = 0; i < dots.length; i++) {
        var dot = dots[i];

        // Oscillate opacity
        dot.currentOpacity += dot.opacitySpeed;
        if (dot.currentOpacity >= dot.targetOpacity || dot.currentOpacity <= BASE_OPACITY_MIN) {
          dot.opacitySpeed = -dot.opacitySpeed;
          dot.currentOpacity = Math.max(BASE_OPACITY_MIN, Math.min(dot.currentOpacity, BASE_OPACITY_MAX));
          dot.targetOpacity = Math.random() * (BASE_OPACITY_MAX - BASE_OPACITY_MIN) + BASE_OPACITY_MIN;
        }

        // Mouse interaction
        var interactionFactor = 0;
        dot.currentRadius = dot.baseRadius;

        if (mouseX !== null && mouseY !== null && activeDots[i]) {
          var dx = dot.x - mouseX;
          var dy = dot.y - mouseY;
          var distSq = dx * dx + dy * dy;

          if (distSq < INTERACTION_RADIUS_SQ) {
            var distance = Math.sqrt(distSq);
            interactionFactor = Math.max(0, 1 - distance / INTERACTION_RADIUS);
            interactionFactor = interactionFactor * interactionFactor;
          }
        }

        var finalOpacity = Math.min(1, dot.currentOpacity + interactionFactor * OPACITY_BOOST);
        dot.currentRadius = dot.baseRadius + interactionFactor * RADIUS_BOOST;

        // Draw
        ctx.beginPath();
        ctx.fillStyle = 'rgba(87, 220, 205, ' + finalOpacity.toFixed(3) + ')';
        ctx.arc(dot.x, dot.y, dot.currentRadius, 0, Math.PI * 2);
        ctx.fill();
      }

      animationFrameId = requestAnimationFrame(animate);
    }

    // ---- Initialize ----
    handleResize();

    window.addEventListener('mousemove', onMouseMove, { passive: true });
    window.addEventListener('resize', handleResize);
    document.documentElement.addEventListener('mouseleave', onMouseLeave);

    animationFrameId = requestAnimationFrame(animate);

    // Return cleanup function
    return function cleanup() {
      window.removeEventListener('resize', handleResize);
      window.removeEventListener('mousemove', onMouseMove);
      document.documentElement.removeEventListener('mouseleave', onMouseLeave);
      if (animationFrameId) cancelAnimationFrame(animationFrameId);
    };
  };
})();
