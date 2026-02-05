/**
 * Sparkle Particle System
 * Vanilla canvas port of the SparklesCore component from the design reference.
 * Renders floating white particles with oscillating opacity.
 */
(function () {
  'use strict';

  var canvas = document.getElementById('sparkle-canvas');
  if (!canvas) return;

  var ctx = canvas.getContext('2d');
  var particles = [];
  var PARTICLE_COUNT = 800;
  var MIN_SIZE = 0.4;
  var MAX_SIZE = 1.0;
  var MIN_SPEED = 0.1;
  var MAX_SPEED = 0.6;
  var MIN_OPACITY = 0.1;
  var MAX_OPACITY = 1.0;

  function resize() {
    var parent = canvas.parentElement;
    if (!parent) return;
    canvas.width = parent.clientWidth;
    canvas.height = parent.clientHeight;
  }

  function createParticle(randomY) {
    return {
      x: Math.random() * canvas.width,
      y: randomY ? Math.random() * canvas.height : Math.random() * canvas.height,
      r: MIN_SIZE + Math.random() * (MAX_SIZE - MIN_SIZE),
      opacity: MIN_OPACITY + Math.random() * (MAX_OPACITY - MIN_OPACITY),
      opacitySpeed: (Math.random() < 0.5 ? 1 : -1) * (0.004 + Math.random() * 0.012),
      dx: (Math.random() - 0.5) * 2 * (MIN_SPEED + Math.random() * (MAX_SPEED - MIN_SPEED)),
      dy: (Math.random() - 0.5) * 2 * (MIN_SPEED + Math.random() * (MAX_SPEED - MIN_SPEED))
    };
  }

  function init() {
    resize();
    particles = [];
    for (var i = 0; i < PARTICLE_COUNT; i++) {
      particles.push(createParticle(true));
    }
  }

  function animate() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    for (var i = 0; i < particles.length; i++) {
      var p = particles[i];

      // Oscillate opacity
      p.opacity += p.opacitySpeed;
      if (p.opacity <= MIN_OPACITY || p.opacity >= MAX_OPACITY) {
        p.opacitySpeed *= -1;
        p.opacity = Math.max(MIN_OPACITY, Math.min(MAX_OPACITY, p.opacity));
      }

      // Move
      p.x += p.dx;
      p.y += p.dy;

      // Wrap around edges
      if (p.x < -5) p.x = canvas.width + 5;
      if (p.x > canvas.width + 5) p.x = -5;
      if (p.y < -5) p.y = canvas.height + 5;
      if (p.y > canvas.height + 5) p.y = -5;

      // Draw
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(255, 255, 255, ' + p.opacity.toFixed(3) + ')';
      ctx.fill();
    }

    requestAnimationFrame(animate);
  }

  window.addEventListener('resize', function () {
    resize();
  });

  init();
  animate();
})();
