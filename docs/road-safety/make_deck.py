"""Builds the 10-slide pitch deck as a PDF. Edit the text below and run: python3 docs/road-safety/make_deck.py

Needs reportlab (pip install reportlab). Uses Arial from macOS; set FONT_DIR for another system.
"""
import os
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONT_DIR = os.environ.get("FONT_DIR", "/System/Library/Fonts/Supplemental/")
pdfmetrics.registerFont(TTFont("R", FONT_DIR + "Arial.ttf"))
pdfmetrics.registerFont(TTFont("B", FONT_DIR + "Arial Bold.ttf"))
pdfmetrics.registerFont(TTFont("U", FONT_DIR + "Arial Unicode.ttf"))  # has Devanagari

W, H = 1280, 720
INK = colors.HexColor("#16202b")
SUB = colors.HexColor("#5b6673")
NAVY = colors.HexColor("#0f3b5f")
PAPER = colors.HexColor("#f6f3ee")
CARD = colors.white
LINE = colors.HexColor("#ded8cf")
COOL = colors.HexColor("#1d7a3e")
WARM = colors.HexColor("#b7791f")
STRAIN = colors.HexColor("#c4561d")
DANGER = colors.HexColor("#b42318")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Thakaan — Pitch deck.pdf")
TOTAL = 10


def text(c, x, y, s, size=20, font="R", color=INK, width=None, leading=None):
    """Draws wrapped text with its top at y. Returns the y below the last line."""
    leading = leading or size * 1.3
    lines = simpleSplit(s, font, size, width) if width else [s]
    c.setFont(font, size); c.setFillColor(color)
    for ln in lines:
        y -= size
        c.drawString(x, y, ln)
        y -= leading - size
    return y


def page(c, n, kicker, title):
    c.setFillColor(PAPER); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY); c.rect(0, H - 8, W, 8, fill=1, stroke=0)
    text(c, 72, H - 52, kicker.upper(), 15, "B", NAVY)
    y = text(c, 72, H - 78, title, 38, "B", INK, W - 144, 46)
    c.setFont("R", 12); c.setFillColor(SUB)
    c.drawString(72, 30, "Thakaan · Road Safety Innovation Challenge 2027 · Theme 2: Protecting Two-Wheeler Riders")
    c.drawRightString(W - 72, 30, f"{n} / {TOTAL}")
    return y - 18


def card_h(w, head, body, head_size=24, body_size=20):
    """Height a card needs for its text."""
    hl = len(simpleSplit(head, "B", head_size, w - 50)); bl = len(simpleSplit(body, "R", body_size, w - 50))
    return 22 + hl * head_size * 1.25 + 8 + bl * body_size * 1.4 + 26


def row(c, y, heads_bodies, accents, head_size=24, body_size=20, gap=28):
    """Cards side by side, all as tall as the tallest. Returns the y below them."""
    n = len(heads_bodies); w = (W - 144 - gap * (n - 1)) / n
    h = max(card_h(w, hb[0], hb[1], head_size, body_size) for hb in heads_bodies)
    for i, (hd, bd) in enumerate(heads_bodies):
        card(c, 72 + i * (w + gap), y, w, h, hd, bd, accents[i], head_size, body_size)
    return y - h


def card(c, x, y, w, h, head, body, accent=NAVY, head_size=24, body_size=20):
    c.setFillColor(CARD); c.setStrokeColor(LINE); c.setLineWidth(1.5)
    c.roundRect(x, y - h, w, h, 14, fill=1, stroke=1)
    c.setFillColor(accent); c.roundRect(x, y - h, 8, h, 4, fill=1, stroke=0)
    yy = text(c, x + 28, y - 22, head, head_size, "B", accent, w - 50, head_size * 1.25)
    text(c, x + 28, yy - 8, body, body_size, "R", INK, w - 50, body_size * 1.4)


def bullets(c, x, y, items, size=20, width=1100, gap=10, color=INK):
    for it in items:
        c.setFillColor(NAVY); c.circle(x + 6, y - size * 0.62, 4.5, fill=1, stroke=0)
        y = text(c, x + 24, y, it, size, "R", color, width - 24, size * 1.35) - gap
    return y


def stat(c, x, y, w, big, label, src, color=NAVY):
    text(c, x, y, big, 56, "B", color)
    yy = text(c, x, y - 72, label, 18, "R", INK, w, 24)
    text(c, x, yy - 4, src, 12, "R", SUB, w, 16)


def build():
    c = canvas.Canvas(OUT, pagesize=(W, H))
    c.setTitle("Thakaan: pitch deck"); c.setAuthor("Team Chole Bhature")

    # 1. Cover
    c.setFillColor(NAVY); c.rect(0, 0, W, H, fill=1, stroke=0)
    text(c, 90, 560, "THAKAAN", 24, "B", colors.HexColor("#9fc3e0")); text(c, 222, 560, "थकान", 24, "U", colors.HexColor("#9fc3e0"))
    text(c, 90, 520, "Keeping heat-tired delivery riders off the road", 54, "B", colors.white, 1000, 64)
    text(c, 90, 360, "A phone app that tells a rider to stop before heat and tiredness cause a crash, "
                     "and gets help to them if one happens. Offline, on the phone they already carry.",
         24, "R", colors.HexColor("#dbe7f1"), 980, 34)
    text(c, 90, 150, "Road Safety Innovation Challenge 2027 · Theme 2: Protecting Two-Wheeler Riders", 18, "B", colors.white)
    text(c, 90, 118, "Team Chole Bhature", 18, "R", colors.HexColor("#dbe7f1"))
    c.showPage()

    # 2. Novelty first
    y = page(c, 2, "What is new", "We judge crash risk from the rider's body, not from the road")
    yb = row(c, y, [
        ("Fit to ride, or not", "A 2-minute check before each ride: eyes, pulse, tapping, symptoms, plus the day's heat. "
                                "Danger means do not ride. 'Fit' needs positive evidence."),
        ("Voice only at speed", "Drowsy eyes or rising heat strain while riding: the phone says 'pull over in shade, 5 minutes', "
                                "in Hindi, Kannada, Tamil, Telugu or English. No taps while moving."),
        ("Crash help that doesn't wait", "Speed, impact, then stopped: it asks 'are you OK?' even if the rider is moving about, "
                                         "then crew, supervisor, SMS and 112."),
    ], [COOL, STRAIN, DANGER])
    text(c, 72, yb - 44, "No wearable. No internet permission. Losing information can never lower a warning.", 24, "B", NAVY)
    c.showPage()

    # 3. Problem
    y = page(c, 3, "The problem", "Young riders, long hours, hot roads, and nothing tells them to stop")
    col = (W - 144 - 3 * 30) / 4
    xs = [72 + i * (col + 30) for i in range(4)]
    stat(c, xs[0], y, col, "46.2%", "of India's road deaths in 2024 were two-wheeler occupants", "Challenge brief, 2024 data", DANGER)
    stat(c, xs[1], y, col, "1.18×", "road deaths on extremely hot days vs ideal days, 272 cities", "SALURBAL, Drexel University, 2025", STRAIN)
    stat(c, xs[2], y, col, "9.5%", "of crashes had a drowsy driver, measured by eye closure", "AAA Foundation (car drivers)", WARM)
    stat(c, xs[3], y, col, "27%", "of 1,000 Indian platform workers reported a traffic accident", "2025 survey, self-reported", NAVY)
    bullets(c, 72, y - 250, [
        "Heat and tiredness slow reactions before the rider feels ill. The rider is the last to notice.",
        "Delivery riders ride 8 to 12 hours under time pressure, in exactly the 18 to 45 age group (66.1% of deaths).",
        "After a solo crash, a hurt rider may not be able to call for help.",
    ], 23, W - 144, 12)
    c.showPage()

    # 4. Who and where
    y = page(c, 4, "Road users and place", "App-based delivery riders on two-wheelers in hot Indian cities")
    row(c, y, [
        ("Who it protects", "Food, grocery and parcel delivery riders on two-wheelers, mostly aged 18 to 45, riding 8 to 12 hours a day. "
                            "It does not protect pedestrians, and we do not claim it does."),
        ("Where, and who deploys it", "Hot Indian cities; this build carries an offline map of central Bengaluru, and any city's "
                                      "OpenStreetMap extract can be added. Any Android 13+ phone. A delivery platform or rider union "
                                      "offers it; the rider keeps the data, the platform sees only a level."),
    ], [NAVY, NAVY], 26, 22)
    c.showPage()

    # 5. Before a ride
    y = page(c, 5, "Before a ride", "A 2-minute pickup check decides: ride, rest, or look again")
    levels = [("Cool", COOL, "Fit to ride"), ("Warming", WARM, "Fit, drink water first"),
              ("Strained", STRAIN, "Rest 5 min, then check again"), ("Danger", DANGER, "Do not ride. Rest 10 min")]
    lw = (W - 144 - 3 * 24) / 4
    for i, (name, colr, act) in enumerate(levels):
        x = 72 + i * (lw + 24)
        c.setFillColor(colr); c.roundRect(x, y - 150, lw, 150, 14, fill=1, stroke=0)
        text(c, x + 22, y - 24, name, 28, "B", colors.white)
        text(c, x + 22, y - 76, act, 21, "R", colors.white, lw - 40, 27)
    bullets(c, 72, y - 200, [
        "Inputs: front camera (eye closure, yawns), rear camera and torch (fingertip pulse), a tapping game, symptoms, and the day's sun and heat.",
        "Drowsy eyes or a reported symptom also mean rest first.",
        "If the camera cannot see the eyes, the answer is 'look again', never 'fit'.",
    ], 22, W - 144, 12)
    c.showPage()

    # 6. While riding
    y = page(c, 6, "While riding", "A spoken pull-over guard: the screen is never the channel at speed")
    steps = [("Watch", "Front camera reads the eyes in short windows, never at stops, near the drop point or when the phone is hot."),
             ("Speak", "Drowsy signs, or Strained or Danger: 'Pull over in shade and drink water. It takes 5 minutes.'"),
             ("Repeat", "Still moving a minute later: said again, and counted as not followed."),
             ("Thank", "Stopped for 10 s: 'Good. Rest and drink water. Check again before you ride.'")]
    yb = row(c, y, [(f"{i + 1}. {h}", b) for i, (h, b) in enumerate(steps)], [NAVY] * 4, 24, 19, 24)
    text(c, 72, yb - 44, "No speed reading counts as moving, so a lost GPS fix never silences a warning.", 22, "B", NAVY)
    c.showPage()

    # 7. After a crash
    y = page(c, 7, "After a crash", "Detected from speed and impact, then a timed help ladder")
    det = ("Riding at 15 km/h or more, a 3 g impact, then still stopped 8 s later. It does not wait for the "
           "body to lie still, so a hurt rider who is moving is still asked. Riding on afterwards (a pothole) cancels it.")
    card(c, 72, y, 520, card_h(520, "Detection", det), "Detection", det, DANGER)
    ladder = [("0 s", "\"Are you OK?\" spoken, strong vibration"), ("\"I'm OK\"", "Stand up and walk, or the crew is asked"),
              ("No answer", "Crew nearby (Bluetooth, no internet) and supervisor at once"),
              ("~1 min", "SMS with location to the emergency contact; 112 shown")]
    yy = y - 6
    for k, v in ladder:
        c.setFillColor(DANGER); c.circle(640, yy - 15, 8, fill=1, stroke=0)
        text(c, 664, yy, k, 21, "B", INK)
        yy = text(c, 810, yy, v, 21, "R", INK, 400, 28) - 24
    c.showPage()

    # 8. How it is built
    y = page(c, 8, "How it is built", "One phone, offline, fail-safe and private")
    bullets(c, 72, y, [
        "Kotlin and Jetpack Compose on Android; all sensing and scoring on the phone. The app has no internet permission.",
        "Strain level from body (pulse, a core-temperature trend filter), brain (eyes, tapping, tremor) and exposure (sun, shade, wet-bulb heat, time since rest).",
        "Fail-safe rule: losing information (no GPS, no face, no pulse) can never lower a warning, checked by a property test over 1,500 random degraded shifts.",
        "Privacy: pulse, face and voice never leave the phone. A supervisor sees only the level and coarse reasons.",
        "Offline map with shade-aware routing: at Strained or Danger it favours shade and adds a water stop, with the extra minutes shown.",
    ], 23, W - 144, 16)
    c.showPage()

    # 9. Evidence and limits
    y = page(c, 9, "Evidence and honest limits", "What we have shown, and where it fails")
    row(c, y, [
        ("Shown", "572 automated tests pass, 16 of them new for riding: crash, pothole, hard braking, short stop, lost GPS, "
                  "phone dropped while parked, and a full crash through the engine. On an emulator: setup, sensing, the "
                  "fall countdown, crew, supervisor, SMS and 112, offline routing."),
        ("Not shown yet", "No accuracy figure for crash or drowsiness detection: the thresholds are design values. "
                          "Night, rain and tinted or fogged visors hide the eyes (no warning, never a false 'fit'). "
                          "A phone falling off its mount looks like a crash. Under 15 km/h is missed. "
                          "Never tried on a real ride or a real watch."),
    ], [COOL, DANGER], 26, 21)
    c.showPage()

    # 10. Deployment and pilot
    y = page(c, 10, "From pilot to platform", "Runs on the rider's phone, with no server to pay for")
    bullets(c, 72, y, [
        "Pilot: about 50 riders for 4 weeks in one city, against a matched group: crashes, near misses, and how often riders pulled over when told to.",
        "Before the pilot: staged drops of a mounted phone and logged rides over potholes and speed breakers, to set the crash thresholds.",
        "Deploy through a delivery platform or rider union as an opt-in safety feature. Ask the platform not to penalise a rest the app asked for.",
        "Cost after the pilot: app upkeep and yearly map updates. No server, no data plan.",
    ], 23, W - 144, 16)
    text(c, 72, 130, "Code, README and demo: everything shown runs from the repository.", 23, "B", NAVY)
    c.showPage()
    c.save()


if __name__ == "__main__":
    build()
    print(OUT)
