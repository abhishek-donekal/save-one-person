"""Carousels for the week of 2026-12-28 (1080x1350, navy/gold, Save One Person heart logo).
Fri 1/1 course lesson (Day 12 "Dream"), Sat 1/2 myths about living kidney donation, Sun 1/3 Health Hacks.
Text comes only from the site (src/lib/course/lessons.ts, /living-kidney-donation-myths-facts) and Lauren's
own approved Health Hack captions. Usage: python3 carousels-week-2026-12-28.py OUTDIR
"""
import os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
LOGO = Image.open(f"{REPO}/public/images/save-one-person-heart-logo.png").convert("RGBA")
OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
POPL = "/usr/share/fonts/truetype/google-fonts/Poppins-Light.ttf"
NAVY = (14, 29, 69); NAVY2 = (22, 42, 92); GOLD = (255, 204, 0); WHITE = (255, 255, 255); RED = (255, 120, 120)
W, H = 1080, 1350


def font(size, light=False):
    return ImageFont.truetype(POPL if light else POP, size)


def base(n, total):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    d.rectangle((0, H - 120, W, H), fill=NAVY2)
    # logo on white pill, top left
    lg = LOGO.resize((260, 130))
    d.rounded_rectangle((40, 36, 320, 180), 22, fill=WHITE)
    im.paste(lg, (50, 43), lg)
    d.text((W - 60 - d.textlength(f"{n}/{total}", font=font(34)), 70), f"{n}/{total}", font=font(34), fill=GOLD)
    t = "Saveonepersonnow.org"
    d.text(((W - d.textlength(t, font=font(40))) / 2, H - 92), t, font=font(40), fill=GOLD)
    return im, d


def block(d, y, text, size, color, width_chars, light=False, gap=1.18):
    f = font(size, light)
    for line in textwrap.wrap(text, width_chars):
        d.text(((W - d.textlength(line, font=f)) / 2, y), line, font=f, fill=color)
        y += int(size * gap)
    return y


def deck(name, slides):
    total = len(slides)
    for i, s in enumerate(slides, 1):
        im, d = base(i, total)
        # measure, then centre the text vertically between the logo and the bottom band
        hgt = 0
        for text, size, color, wc, *rest in s["parts"]:
            hgt += len(textwrap.wrap(text, wc)) * int(size * 1.18) + 30
        y = 200 + max(0, (H - 120 - 200 - hgt) // 2)
        for text, size, color, wc, *rest in s["parts"]:
            light = bool(rest and rest[0])
            y = block(d, y, text, size, color, wc, light) + 30
        p = f"{OUT}/{name}-{i}.jpg"
        im.save(p, quality=92)
        print(p)


# Fri Jan 1: course lesson, Day 12 "Dream" (How to Create a Miracle)
deck("course-dream", [
    {"y": 330, "parts": [("NEW YEAR, NEW DREAM", 64, GOLD, 22), ("Your 2027 miracle starts with one big dream", 76, WHITE, 18),
                         ("A lesson from How to Create a Miracle", 40, WHITE, 40, True)]},
    {"y": 300, "parts": [("Life can teach us to stop dreaming.", 64, WHITE, 22),
                         ("Disappointments pile up and we start protecting our hearts by wanting less.", 46, WHITE, 34, True),
                         ("This year, dream big again, without apologizing.", 56, GOLD, 26)]},
    {"y": 280, "parts": [("A doctor told Lauren that families of patients in a coma should stop hoping.", 50, WHITE, 32),
                         ("A week later, a mother hugged her seven-year-old son, who had been in a coma for months:", 44, WHITE, 36, True),
                         ("\"He's my miracle child.\"", 66, GOLD, 22)]},
    {"y": 290, "parts": [("TRY THIS TODAY", 52, GOLD, 30), ("1. Set a timer for 10 minutes. Write your biggest dream as if anything were possible.", 44, WHITE, 38),
                         ("2. Underline the part that excites you most.", 44, WHITE, 38),
                         ("3. Write three miracles you already have.", 44, WHITE, 38)]},
    {"y": 380, "parts": [("Dream and stay grateful at the same time,", 62, WHITE, 24), ("so you're rich either way.", 70, GOLD, 22)]},
    {"y": 330, "parts": [("Try Day 1 of the course free", 64, WHITE, 22), ("saveonepersonnow.org/ miracle-course/free-lesson", 50, GOLD, 26),
                         ("Creating miracles through the media, one story at a time", 40, WHITE, 36, True)]},
])

# Sat Jan 2: myths about living kidney donation
MYTHS = [
    ("Only family members can donate a kidney.", "Friends, coworkers and even complete strangers can be living donors."),
    ("If I'm not a match, I can't help.", "Through a paired kidney exchange (a kidney swap), you donate to a patient who matches you, and your loved one gets a kidney from a donor who matches them."),
    ("You can't live a normal life with one kidney.", "Most people live a full, healthy life with one kidney. The transplant center checks first that donating is safe for you."),
    ("The donor has to pay for the testing and surgery.", "The patient's transplant center does the testing, usually at no cost to the donor. The donor's medical costs are usually covered by the recipient's insurance."),
    ("If I sign up or get tested, I have to go through with it.", "Signing up never commits you. A potential donor can stop at any time, for any reason."),
]
slides = [{"y": 330, "parts": [("5 MYTHS", 110, GOLD, 12), ("about living kidney donation", 70, WHITE, 20), ("Swipe for the facts", 42, WHITE, 30, True)]}]
for m, f in MYTHS:
    slides.append({"y": 260, "parts": [("MYTH", 46, RED, 20), (m, 58, WHITE, 26), ("FACT", 46, GOLD, 20), (f, 46, WHITE, 34, True)]})
slides.append({"y": 330, "parts": [("Could you be someone's living kidney donor?", 66, WHITE, 22), ("saveonepersonnow.org/ urgent-requests", 52, GOLD, 26),
                                   ("Share this with one person who should know.", 42, WHITE, 34, True)]})
deck("myths", slides)

# Sun Jan 3: Health Hacks from the Save One Person archive (Lauren's own tips, already approved in her Shorts)
deck("health-hacks", [
    {"y": 330, "parts": [("HEALTH HACK", 100, GOLD, 14), ("Lauren's morning routine for the new year", 70, WHITE, 20),
                         ("From the Save One Person Archive", 40, WHITE, 36, True)]},
    {"y": 330, "parts": [("1", 120, GOLD, 4), ("Water with fresh lemon, first thing", 66, WHITE, 22),
                         ("Start your day with it.", 44, WHITE, 34, True)]},
    {"y": 330, "parts": [("2", 120, GOLD, 4), ("Celery juice, 30 minutes later", 66, WHITE, 22),
                         ("An easy habit that doesn't feel like a diet.", 44, WHITE, 34, True)]},
    {"y": 330, "parts": [("3", 120, GOLD, 4), ("Ditch the sausage", 72, WHITE, 22),
                         ("Food is nature's medicine.", 48, WHITE, 34, True)]},
    {"y": 360, "parts": [("Save this and try it tomorrow morning.", 64, WHITE, 22), ("Personal tip, not medical advice.", 42, WHITE, 36, True)]},
    {"y": 330, "parts": [("Every story we share helps someone find a living kidney donor.", 58, WHITE, 26), ("saveonepersonnow.org/donate", 54, GOLD, 30),
                         ("Creating miracles through the media, one story at a time", 40, WHITE, 36, True)]},
])
