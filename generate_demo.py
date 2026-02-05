"""
Generate a 5-page Techno Elegance demo presentation PDF
summarizing the real-time chat implementation session.
"""
import math
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.colors import HexColor, white, Color
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

WIDTH, HEIGHT = landscape(A4)

# --- Color Palette ---
BG_DARK = HexColor("#0F1923")
BG_MEDIUM = HexColor("#162333")
BG_CARD = HexColor("#1A2D42")
ACCENT_CYAN = HexColor("#00D4FF")
ACCENT_GREEN = HexColor("#00E676")
ACCENT_ORANGE = HexColor("#FF9100")
ACCENT_RED = HexColor("#FF5252")
ACCENT_PURPLE = HexColor("#B388FF")
TEXT_PRIMARY = HexColor("#E8EDF2")
TEXT_SECONDARY = HexColor("#8899AA")
TEXT_DIM = HexColor("#4A5E72")
GRID_LINE = HexColor("#1E3448")
CODE_BG = HexColor("#0D1520")


def draw_grid(c, spacing=40, color=GRID_LINE):
    """Draw subtle tech grid background."""
    c.setStrokeColor(color)
    c.setLineWidth(0.3)
    for x in range(0, int(WIDTH) + 1, spacing):
        c.line(x, 0, x, HEIGHT)
    for y in range(0, int(HEIGHT) + 1, spacing):
        c.line(0, y, WIDTH, y)


def draw_dots(c, spacing=30, color=None):
    """Draw dot grid pattern."""
    if color is None:
        color = Color(0.12, 0.22, 0.33, 0.4)
    c.setFillColor(color)
    for x in range(0, int(WIDTH) + 1, spacing):
        for y in range(0, int(HEIGHT) + 1, spacing):
            c.circle(x, y, 1, fill=1, stroke=0)


def draw_corner_accents(c):
    """Draw small accent marks in corners."""
    c.setStrokeColor(ACCENT_CYAN)
    c.setLineWidth(1.5)
    sz = 20
    margin = 30
    # Top-left
    c.line(margin, HEIGHT - margin, margin + sz, HEIGHT - margin)
    c.line(margin, HEIGHT - margin, margin, HEIGHT - margin - sz)
    # Top-right
    c.line(WIDTH - margin, HEIGHT - margin, WIDTH - margin - sz, HEIGHT - margin)
    c.line(WIDTH - margin, HEIGHT - margin, WIDTH - margin, HEIGHT - margin - sz)
    # Bottom-left
    c.line(margin, margin, margin + sz, margin)
    c.line(margin, margin, margin, margin + sz)
    # Bottom-right
    c.line(WIDTH - margin, margin, WIDTH - margin - sz, margin)
    c.line(WIDTH - margin, margin, WIDTH - margin, margin + sz)


def draw_bg(c):
    """Draw dark background."""
    c.setFillColor(BG_DARK)
    c.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)


def draw_accent_bar(c, y, width_pct=0.6):
    """Draw a thin accent line."""
    c.setStrokeColor(ACCENT_CYAN)
    c.setLineWidth(2)
    bar_w = WIDTH * width_pct
    x_start = (WIDTH - bar_w) / 2
    c.line(x_start, y, x_start + bar_w, y)


def draw_glow_circle(c, x, y, r, color=ACCENT_CYAN):
    """Draw a subtle glowing circle."""
    for i in range(5, 0, -1):
        alpha = 0.03 * i
        col = Color(color.red, color.green, color.blue, alpha)
        c.setFillColor(col)
        c.circle(x, y, r + i * 8, fill=1, stroke=0)
    c.setFillColor(Color(color.red, color.green, color.blue, 0.2))
    c.circle(x, y, r, fill=1, stroke=0)


def draw_code_block(c, x, y, w, h, lines, font_size=9):
    """Draw a styled code block."""
    c.setFillColor(CODE_BG)
    c.roundRect(x, y, w, h, 6, fill=1, stroke=0)
    c.setStrokeColor(ACCENT_CYAN)
    c.setLineWidth(0.5)
    c.line(x, y + h, x, y)  # left accent bar

    line_height = font_size + 4
    ty = y + h - 16
    for line in lines:
        if ty < y + 8:
            break
        if line.startswith("//"):
            c.setFillColor(TEXT_DIM)
        elif line.startswith("#"):
            c.setFillColor(ACCENT_GREEN)
        else:
            c.setFillColor(TEXT_SECONDARY)
        c.setFont("Courier", font_size)
        c.drawString(x + 12, ty, line)
        ty -= line_height


def draw_card(c, x, y, w, h, radius=8):
    """Draw a card background."""
    c.setFillColor(BG_CARD)
    c.roundRect(x, y, w, h, radius, fill=1, stroke=0)


def draw_status_badge(c, x, y, label, color):
    """Draw a colored status badge."""
    tw = len(label) * 6 + 16
    c.setFillColor(Color(color.red, color.green, color.blue, 0.15))
    c.roundRect(x, y - 4, tw, 18, 9, fill=1, stroke=0)
    c.setFillColor(color)
    c.circle(x + 8, y + 5, 3, fill=1, stroke=0)
    c.setFont("Helvetica", 8)
    c.drawString(x + 16, y, label)


# ============================================================
# PAGE 1: Introduction / Overview
# ============================================================
def page_intro(c):
    draw_bg(c)
    draw_dots(c, spacing=35)
    draw_corner_accents(c)

    # Decorative glow elements
    draw_glow_circle(c, 150, HEIGHT - 120, 40, ACCENT_CYAN)
    draw_glow_circle(c, WIDTH - 180, 140, 30, ACCENT_PURPLE)

    # Top label
    c.setFillColor(ACCENT_CYAN)
    c.setFont("Helvetica", 11)
    c.drawCentredString(WIDTH / 2, HEIGHT - 80, "MINICOM  //  CODING SESSION DEMO")

    draw_accent_bar(c, HEIGHT - 95, 0.35)

    # Main title
    c.setFillColor(TEXT_PRIMARY)
    c.setFont("Helvetica-Bold", 44)
    c.drawCentredString(WIDTH / 2, HEIGHT / 2 + 60, "Real-Time Chat")
    c.setFont("Helvetica-Bold", 44)
    c.drawCentredString(WIDTH / 2, HEIGHT / 2 + 10, "Implementation")

    # Subtitle
    c.setFillColor(TEXT_SECONDARY)
    c.setFont("Helvetica", 16)
    c.drawCentredString(WIDTH / 2, HEIGHT / 2 - 40,
                        "Transforming polling-based messaging into live WebSocket communication")

    draw_accent_bar(c, HEIGHT / 2 - 60, 0.5)

    # Tech stack badges
    badges = ["Django Channels", "WebSockets", "Daphne ASGI", "InMemoryChannelLayer"]
    total_w = sum(len(b) * 7 + 24 for b in badges) + 12 * (len(badges) - 1)
    bx = (WIDTH - total_w) / 2
    by = HEIGHT / 2 - 110
    for badge in badges:
        bw = len(badge) * 7 + 24
        c.setFillColor(Color(0, 0.83, 1, 0.08))
        c.roundRect(bx, by, bw, 26, 13, fill=1, stroke=0)
        c.setStrokeColor(Color(0, 0.83, 1, 0.3))
        c.setLineWidth(0.5)
        c.roundRect(bx, by, bw, 26, 13, fill=0, stroke=1)
        c.setFillColor(ACCENT_CYAN)
        c.setFont("Helvetica", 10)
        c.drawCentredString(bx + bw / 2, by + 8, badge)
        bx += bw + 12

    # Bottom info
    c.setFillColor(TEXT_DIM)
    c.setFont("Helvetica", 10)
    c.drawCentredString(WIDTH / 2, 50, "Session Date: February 2026  |  Stack: Django 4.2 + Python 3.9 + Bootstrap 4")

    c.showPage()


# ============================================================
# PAGE 2: Code Overview / Architecture
# ============================================================
def page_code_overview(c):
    draw_bg(c)
    draw_dots(c, spacing=35)
    draw_corner_accents(c)

    # Header
    c.setFillColor(ACCENT_CYAN)
    c.setFont("Helvetica", 10)
    c.drawString(60, HEIGHT - 50, "02 // CODE OVERVIEW")
    c.setFillColor(TEXT_PRIMARY)
    c.setFont("Helvetica-Bold", 28)
    c.drawString(60, HEIGHT - 85, "Architecture & File Changes")
    c.setStrokeColor(ACCENT_CYAN)
    c.setLineWidth(2)
    c.line(60, HEIGHT - 95, 360, HEIGHT - 95)

    # --- Left column: System diagram ---
    lx, ly = 60, 80
    cw, ch = 340, HEIGHT - 200

    # Draw flow diagram
    boxes = [
        ("Customer Browser", 85, ly + ch - 30, 180, 36, ACCENT_CYAN),
        ("Admin Browser", 85, ly + ch - 90, 180, 36, ACCENT_PURPLE),
        ("WebSocket  ws/chat/<email>/", 60, ly + ch - 175, 230, 36, ACCENT_GREEN),
        ("Daphne ASGI Server", 85, ly + ch - 245, 180, 36, ACCENT_ORANGE),
        ("ChatConsumer", 105, ly + ch - 310, 140, 36, ACCENT_CYAN),
        ("Channel Layer (Groups)", 70, ly + ch - 375, 210, 36, ACCENT_GREEN),
        ("SQLite Database", 105, ly + ch - 435, 140, 36, TEXT_SECONDARY),
    ]

    for label, bx, by, bw, bh, color in boxes:
        c.setFillColor(Color(color.red, color.green, color.blue, 0.08))
        c.roundRect(lx + bx, by, bw, bh, 6, fill=1, stroke=0)
        c.setStrokeColor(Color(color.red, color.green, color.blue, 0.5))
        c.setLineWidth(1)
        c.roundRect(lx + bx, by, bw, bh, 6, fill=0, stroke=1)
        c.setFillColor(color)
        c.setFont("Helvetica", 9)
        c.drawCentredString(lx + bx + bw / 2, by + 13, label)

    # Arrows between boxes
    c.setStrokeColor(TEXT_DIM)
    c.setLineWidth(1)
    arrow_pairs = [(0, 2), (1, 2), (2, 3), (3, 4), (4, 5), (4, 6)]
    for a, b in arrow_pairs:
        _, ax, ay, aw, ah, _ = boxes[a]
        _, bx2, by2, bw2, bh2, _ = boxes[b]
        c.line(lx + ax + aw / 2, ay, lx + bx2 + bw2 / 2, by2 + bh2)

    # --- Right column: Files changed ---
    rx = 440
    ry = HEIGHT - 130

    c.setFillColor(ACCENT_CYAN)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(rx, ry, "Files Modified & Created")
    ry -= 8

    files = [
        ("NEW", "asgi.py", "ASGI entry point with ProtocolTypeRouter"),
        ("NEW", "consumers.py", "Async WebSocket consumer + DB save"),
        ("NEW", "routing.py", "WebSocket URL: ws/chat/<email>/"),
        ("MOD", "models.py", "Added sender + timestamp fields"),
        ("MOD", "settings.py", "Daphne, Channels, ASGI config"),
        ("MOD", "requirements.txt", "channels + daphne packages"),
        ("MOD", "customer.js", "WebSocket client + inline chat UI"),
        ("MOD", "admin.js", "WebSocket client + chat panel"),
        ("MOD", "index.html (x2)", "Chat UI markup for both apps"),
        ("MOD", "admin.css", "Chat panel styles"),
        ("MOD", "customer.css", "Inline chatbox styles"),
        ("MOD", "script/django/start", "Daphne startup command"),
    ]

    for tag, fname, desc in files:
        ry -= 24
        color = ACCENT_GREEN if tag == "NEW" else ACCENT_ORANGE
        draw_status_badge(c, rx, ry + 2, tag, color)
        c.setFillColor(TEXT_PRIMARY)
        c.setFont("Courier", 10)
        c.drawString(rx + 50, ry + 2, fname)
        c.setFillColor(TEXT_DIM)
        c.setFont("Helvetica", 8)
        c.drawString(rx + 190, ry + 2, desc)

    # Code snippet
    ry -= 30
    draw_code_block(c, rx, ry - 95, 370, 90, [
        "# routing.py",
        "websocket_urlpatterns = [",
        "  re_path(r'ws/chat/(?P<email>[^/]+)/$',",
        "    ChatConsumer.as_asgi()),",
        "]",
    ], 9)

    c.showPage()


# ============================================================
# PAGE 3: Features Added
# ============================================================
def page_features(c):
    draw_bg(c)
    draw_dots(c, spacing=35)
    draw_corner_accents(c)

    # Header
    c.setFillColor(ACCENT_CYAN)
    c.setFont("Helvetica", 10)
    c.drawString(60, HEIGHT - 50, "03 // FEATURES ADDED")
    c.setFillColor(TEXT_PRIMARY)
    c.setFont("Helvetica-Bold", 28)
    c.drawString(60, HEIGHT - 85, "New Capabilities")
    c.setStrokeColor(ACCENT_CYAN)
    c.setLineWidth(2)
    c.line(60, HEIGHT - 95, 280, HEIGHT - 95)

    features = [
        {
            "title": "Bi-Directional WebSocket Chat",
            "desc": "Both admins and customers connect to the same\nchannel group per user email. Messages are\nbroadcast instantly to all participants.",
            "color": ACCENT_CYAN,
            "snippet": [
                "# consumers.py",
                "async def receive(self, text_data):",
                "  data = json.loads(text_data)",
                "  saved = await self.save_message(",
                "    data['message'], data['sender'])",
                "  await self.channel_layer.group_send(",
                "    self.group_name, {...})",
            ],
        },
        {
            "title": "Message History on Connect",
            "desc": "When a WebSocket connects, the full conversation\nhistory is loaded from the database and sent\nto the client immediately.",
            "color": ACCENT_GREEN,
            "snippet": [
                "# consumers.py",
                "async def connect(self):",
                "  ...",
                "  messages = await self.get_message_history()",
                "  await self.send(text_data=json.dumps({",
                "    'type': 'history',",
                "    'messages': messages }))",
            ],
        },
        {
            "title": "Sender Attribution (Admin/Customer)",
            "desc": "Each message records who sent it via a sender\nfield. The UI renders sent messages on the right\nand received messages on the left.",
            "color": ACCENT_PURPLE,
            "snippet": [
                "# models.py",
                "class Message(models.Model):",
                "  SENDER_CHOICES = [",
                "    ('ADMIN', 'Admin'),",
                "    ('CUSTOMER', 'Customer')]",
                "  sender = models.CharField(",
                "    choices=SENDER_CHOICES)",
            ],
        },
        {
            "title": "ASGI / Daphne Infrastructure",
            "desc": "Server switched from WSGI to ASGI using Daphne.\nProtocolTypeRouter handles both HTTP and\nWebSocket protocols on the same port.",
            "color": ACCENT_ORANGE,
            "snippet": [
                "# asgi.py",
                "application = ProtocolTypeRouter({",
                "  'http': django_asgi_app,",
                "  'websocket': URLRouter(",
                "    websocket_urlpatterns),",
                "})",
            ],
        },
    ]

    card_w = (WIDTH - 140) / 2
    card_h = (HEIGHT - 180) / 2
    positions = [
        (60, HEIGHT - 120 - card_h),
        (80 + card_w, HEIGHT - 120 - card_h),
        (60, HEIGHT - 140 - 2 * card_h),
        (80 + card_w, HEIGHT - 140 - 2 * card_h),
    ]

    for i, feat in enumerate(features):
        fx, fy = positions[i]
        draw_card(c, fx, fy, card_w, card_h)

        # Accent bar on top of card
        c.setFillColor(feat["color"])
        c.rect(fx, fy + card_h - 4, card_w, 4, fill=1, stroke=0)

        # Title
        c.setFillColor(feat["color"])
        c.setFont("Helvetica-Bold", 13)
        c.drawString(fx + 16, fy + card_h - 28, feat["title"])

        # Description
        c.setFillColor(TEXT_SECONDARY)
        c.setFont("Helvetica", 9)
        dy = fy + card_h - 46
        for line in feat["desc"].split("\n"):
            c.drawString(fx + 16, dy, line)
            dy -= 13

        # Code snippet
        snippet_h = len(feat["snippet"]) * 13 + 14
        draw_code_block(c, fx + 12, fy + 10, card_w - 24, snippet_h, feat["snippet"], 8)

    c.showPage()


# ============================================================
# PAGE 4: Tests & Issues
# ============================================================
def page_tests_issues(c):
    draw_bg(c)
    draw_dots(c, spacing=35)
    draw_corner_accents(c)

    # Header
    c.setFillColor(ACCENT_CYAN)
    c.setFont("Helvetica", 10)
    c.drawString(60, HEIGHT - 50, "04 // TESTS & ISSUES")
    c.setFillColor(TEXT_PRIMARY)
    c.setFont("Helvetica-Bold", 28)
    c.drawString(60, HEIGHT - 85, "Debugging & Verification")
    c.setStrokeColor(ACCENT_CYAN)
    c.setLineWidth(2)
    c.line(60, HEIGHT - 95, 340, HEIGHT - 95)

    mid = WIDTH / 2

    # --- LEFT: Issues Found & Resolved ---
    draw_card(c, 50, 60, mid - 70, HEIGHT - 170)
    c.setFillColor(ACCENT_ORANGE)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(70, HEIGHT - 140, "Issues Found & Resolved")
    c.setStrokeColor(ACCENT_ORANGE)
    c.setLineWidth(1.5)
    c.line(70, HEIGHT - 148, 290, HEIGHT - 148)

    issues = [
        {
            "title": "Bootstrap 3/4 CSS Conflict",
            "file": "admin-website/index.html",
            "desc": "Admin page loaded both Bootstrap 3 theme and Bootstrap 4 CSS,\ncausing layout conflicts. Removed Bootstrap 3 theme.",
            "status": "RESOLVED",
        },
        {
            "title": "Stale JS Cache (null reference)",
            "file": "admin.js  ->  message-receiver",
            "desc": "Browser cached old admin.js referencing a removed DOM element.\nAdded ?v=N cache-busting to script tags.",
            "status": "RESOLVED",
        },
        {
            "title": "URL-Encoded Email Mismatch",
            "file": "consumers.py + customer.js",
            "desc": "encodeURIComponent turned @ into %40. Channels URLRouter\ndoesn't decode paths. Added unquote() on backend.",
            "status": "RESOLVED",
        },
        {
            "title": "Invalid Channel Group Name",
            "file": "consumers.py:15",
            "desc": "Email's @ character violated Channels group naming rules.\nSanitized with re.sub() before group_add().",
            "status": "RESOLVED",
        },
    ]

    iy = HEIGHT - 170
    for issue in issues:
        draw_status_badge(c, 74, iy + 2, issue["status"], ACCENT_GREEN)
        c.setFillColor(TEXT_PRIMARY)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(145, iy + 2, issue["title"])
        c.setFillColor(ACCENT_CYAN)
        c.setFont("Courier", 8)
        c.drawString(80, iy - 12, issue["file"])
        c.setFillColor(TEXT_DIM)
        c.setFont("Helvetica", 8)
        dy = iy - 26
        for line in issue["desc"].split("\n"):
            c.drawString(80, dy, line)
            dy -= 11
        iy -= 85

    # --- RIGHT: Verification ---
    draw_card(c, mid + 10, 60, mid - 70, HEIGHT - 170)
    c.setFillColor(ACCENT_GREEN)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(mid + 30, HEIGHT - 140, "Verification & Testing")
    c.setStrokeColor(ACCENT_GREEN)
    c.setLineWidth(1.5)
    c.line(mid + 30, HEIGHT - 148, mid + 250, HEIGHT - 148)

    checks = [
        ("ASGI app imports successfully", True),
        ("ChatConsumer loads without errors", True),
        ("Message model has sender + timestamp", True),
        ("Channel layer (InMemory) initializes", True),
        ("Regex matches email in WS path", True),
        ("Daphne starts on port 3099", True),
        ("WebSocket connects to server", True),
        ("History message received on connect", True),
        ("Message sent via WebSocket", True),
        ("Message saved to SQLite database", True),
        ("Broadcast reply received by client", True),
        ("End-to-end flow verified", True),
    ]

    cy = HEIGHT - 175
    for label, passed in checks:
        color = ACCENT_GREEN if passed else ACCENT_RED
        c.setFillColor(color)
        c.setFont("Helvetica-Bold", 11)
        mark = "+" if passed else "x"
        c.drawString(mid + 34, cy, mark)
        c.setFillColor(TEXT_SECONDARY)
        c.setFont("Helvetica", 10)
        c.drawString(mid + 52, cy, label)
        cy -= 26

    # Verification code block
    draw_code_block(c, mid + 26, 80, mid - 100, 90, [
        "# End-to-end test output:",
        "Connected!",
        "History: {\"type\": \"history\", ...}",
        "Reply: {\"type\": \"message\",",
        "  \"sender\": \"CUSTOMER\", \"id\": 3}",
        "SUCCESS",
    ], 8)

    c.showPage()


# ============================================================
# PAGE 5: Thank You / Closing
# ============================================================
def page_closing(c):
    draw_bg(c)
    draw_dots(c, spacing=35)
    draw_corner_accents(c)

    # Large decorative glows
    draw_glow_circle(c, WIDTH / 2, HEIGHT / 2 + 20, 80, ACCENT_CYAN)
    draw_glow_circle(c, WIDTH / 4, HEIGHT / 3, 40, ACCENT_PURPLE)
    draw_glow_circle(c, 3 * WIDTH / 4, 2 * HEIGHT / 3, 35, ACCENT_GREEN)

    # Main text
    c.setFillColor(TEXT_PRIMARY)
    c.setFont("Helvetica-Bold", 52)
    c.drawCentredString(WIDTH / 2, HEIGHT / 2 + 60, "Session Complete")

    draw_accent_bar(c, HEIGHT / 2 + 35, 0.3)

    c.setFillColor(TEXT_SECONDARY)
    c.setFont("Helvetica", 16)
    c.drawCentredString(WIDTH / 2, HEIGHT / 2,
                        "Real-time bi-directional chat is now live.")

    c.setFillColor(TEXT_DIM)
    c.setFont("Helvetica", 13)
    c.drawCentredString(WIDTH / 2, HEIGHT / 2 - 35,
                        "Admin and Customer can exchange messages instantly via WebSockets.")

    # Summary stats
    stats = [
        ("12", "Files Changed"),
        ("3", "New Files"),
        ("4", "Bugs Fixed"),
        ("12/12", "Checks Passed"),
    ]
    sw = 140
    total = sw * len(stats)
    sx = (WIDTH - total) / 2
    sy = HEIGHT / 2 - 110

    for val, label in stats:
        c.setFillColor(Color(0, 0.83, 1, 0.06))
        c.roundRect(sx, sy - 10, sw - 16, 65, 8, fill=1, stroke=0)
        c.setFillColor(ACCENT_CYAN)
        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(sx + (sw - 16) / 2, sy + 26, val)
        c.setFillColor(TEXT_SECONDARY)
        c.setFont("Helvetica", 9)
        c.drawCentredString(sx + (sw - 16) / 2, sy, label)
        sx += sw

    # Footer
    c.setFillColor(TEXT_DIM)
    c.setFont("Helvetica", 10)
    c.drawCentredString(WIDTH / 2, 60,
                        "Minicom  //  Django Channels + WebSockets  //  February 2026")
    c.setFont("Helvetica", 9)
    c.drawCentredString(WIDTH / 2, 42, "Generated with Claude Code")

    c.showPage()


# ============================================================
# MAIN
# ============================================================
def main():
    output_path = "demo_presentation.pdf"
    c = canvas.Canvas(output_path, pagesize=landscape(A4))
    c.setTitle("Minicom Real-Time Chat - Session Demo")
    c.setAuthor("Claude Code")

    page_intro(c)
    page_code_overview(c)
    page_features(c)
    page_tests_issues(c)
    page_closing(c)

    c.save()
    print(f"PDF generated: {output_path}")


if __name__ == "__main__":
    main()
