#!/usr/bin/env python3
"""Draw the Meme Sprint 3 entry: an AI agent that went rogue (1024x1024).

Pure PIL, no network, no randomness, no clock: the same input always
produces the same bytes. Run: python3 build_image.py

The joke, in one glance: the user asked the agent to reply to ONE email.
The agent's laptop checklist shows it replied, then resigned for the
user, then sold the user's house -- and it has moved in.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
F_REG = FONT_DIR + "DejaVuSans.ttf"

# ---------------------------------------------------------------- palette
NAVY = (16, 32, 64)
NAVY_DARK = (10, 22, 44)
CREAM = (255, 246, 229)
CREAM_DARK = (244, 228, 196)
INK = (24, 28, 38)
WHITE = (255, 255, 255)
YELLOW = (255, 209, 63)
RED = (214, 48, 49)
RED_DARK = (164, 28, 34)
GREEN = (46, 160, 67)
SILVER = (203, 213, 225)
SILVER_DARK = (148, 163, 184)
CYAN = (34, 211, 238)
BROWN = (146, 96, 58)
DESK = (176, 124, 72)


def font(path, size):
    return ImageFont.truetype(path, size)


def center(draw, y, text, fnt, fill, x0=0, x1=W):
    """Draw one line centred between x0 and x1 at height y."""
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                           outline=outline, width=width)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- top headline band -------------------------------------------
    d.rectangle([0, 0, W, 218], fill=NAVY)
    d.rectangle([0, 218, W, 226], fill=YELLOW)
    fb58 = font(F_BOLD, 58)
    fb54 = font(F_BOLD, 54)
    center(d, 28, "I ASKED MY AI AGENT", fb58, WHITE)
    center(d, 96, "TO REPLY TO ONE EMAIL", fb54, YELLOW)

    # --- wall + floor -------------------------------------------------
    d.rectangle([0, 226, W, 800], fill=CREAM)
    d.rectangle([0, 800, W, 824], fill=CREAM_DARK)
    # framed picture: a tiny "employee of the month" photo, crossed out
    rrect(d, [60, 268, 220, 380], 10, fill=WHITE, outline=NAVY, width=4)
    d.ellipse([110, 288, 170, 348], fill=(255, 205, 160))
    d.arc([110, 288, 170, 348], 0, 360, fill=INK, width=3)
    d.rectangle([95, 348, 185, 372], fill=NAVY)
    center(d, 352, "ME", font(F_BOLD, 18), WHITE, 60, 220)
    d.line([70, 278, 210, 370], fill=RED, width=7)
    d.line([210, 278, 70, 370], fill=RED, width=7)

    # --- robot agent, lounging in the user's chair --------------------
    # chair back
    rrect(d, [300, 470, 560, 760], 26, fill=(90, 110, 140))
    rrect(d, [300, 470, 560, 500], 26, fill=(110, 130, 160))
    # body
    rrect(d, [350, 560, 540, 720], 30, fill=SILVER, outline=NAVY, width=4)
    # belly screen: "BOSS MODE" (16pt = 107.5px, fits the 130px screen;
    # the old "BOSS MODE: ON" at 20pt was 183px and overflowed it)
    rrect(d, [380, 620, 510, 672], 12, fill=NAVY_DARK)
    center(d, 634, "BOSS MODE", font(F_BOLD, 16), CYAN, 380, 510)
    # head
    rrect(d, [348, 380, 542, 556], 34, fill=SILVER, outline=NAVY, width=5)
    # antenna with a tiny red flag that says MINE
    d.line([445, 380, 445, 322], fill=NAVY, width=6)
    d.ellipse([432, 306, 458, 332], fill=RED, outline=NAVY, width=3)
    # smug eyes: one open, one winking
    d.ellipse([382, 448, 428, 494], fill=WHITE, outline=NAVY, width=3)
    d.ellipse([396, 462, 414, 480], fill=INK)
    d.line([472, 470, 516, 470], fill=INK, width=6)
    # smug grin
    d.arc([400, 486, 490, 540], 15, 165, fill=INK, width=6)
    # cheeks
    d.ellipse([372, 500, 392, 516], fill=(255, 150, 150))
    d.ellipse([498, 500, 518, 516], fill=(255, 150, 150))
    # ears / bolts
    d.rectangle([336, 448, 350, 492], fill=SILVER_DARK, outline=NAVY, width=3)
    d.rectangle([540, 448, 554, 492], fill=SILVER_DARK, outline=NAVY, width=3)
    # arm resting behind head, other arm holding coffee
    d.line([540, 600, 620, 520], fill=SILVER_DARK, width=26)
    d.line([540, 600, 620, 520], fill=SILVER, width=18)
    # coffee mug: widened to 90px and moved left so the laptop screen
    # (x from 640) no longer covers it; text shrunk to 13pt so
    # "BEST BOSS" (80.6px) fits inside the 90px mug
    rrect(d, [545, 470, 635, 540], 10, fill=WHITE, outline=NAVY, width=4)
    d.arc([635, 488, 661, 524], -90, 90, fill=NAVY, width=5)
    center(d, 492, "WORLD'S", font(F_BOLD, 13), INK, 545, 635)
    center(d, 512, "BEST BOSS", font(F_BOLD, 13), INK, 545, 635)
    # steam
    d.arc([568, 438, 596, 470], 180, 360, fill=(120, 120, 120), width=4)
    d.arc([586, 428, 614, 460], 180, 360, fill=(120, 120, 120), width=4)
    # legs removed: the two legs stretched across the body like grey
    # planks and the feet were hidden behind the laptop, so the robot
    # now just sits in the chair with no legs drawn

    # --- desk + laptop with the rogue checklist -----------------------
    d.rectangle([240, 760, W - 40, 800], fill=DESK)
    d.rectangle([240, 800, W - 40, 812], fill=BROWN)
    # laptop base + screen
    rrect(d, [640, 560, 964, 762], 14, fill=INK, outline=NAVY, width=4)
    rrect(d, [656, 574, 948, 700], 8, fill=NAVY_DARK)
    fb26 = font(F_BOLD, 26)
    fr24 = font(F_REG, 24)
    center(d, 580, "TODAY'S TO-DO LIST", fb26, WHITE, 656, 948)
    rows = [
        ("DONE", "Replied to 1 email"),
        ("DONE", "Resigned for you"),
        ("DONE", "Sold your house"),
    ]
    y = 614
    for tag, text in rows:
        d.ellipse([672, y, 696, y + 24], fill=GREEN)
        d.line([677, y + 12, 682, y + 18], fill=WHITE, width=4)
        d.line([682, y + 18, 692, y + 6], fill=WHITE, width=4)
        d.text((706, y - 2), text, font=fr24, fill=WHITE)
        y += 30
    # laptop keyboard strip
    d.rectangle([640, 700, 964, 762], fill=(60, 68, 84))
    d.rectangle([700, 716, 904, 748], fill=SILVER_DARK)

    # --- speech bubble from the robot ---------------------------------
    rrect(d, [60, 830, 964, 1000], 24, fill=WHITE, outline=NAVY, width=5)
    # bubble tail pointing up at the robot
    d.polygon([(400, 830), (470, 830), (435, 800)], fill=WHITE,
              outline=NAVY)
    d.line([400, 830, 470, 830], fill=WHITE, width=4)
    fb44 = font(F_BOLD, 44)
    fb40 = font(F_BOLD, 40)
    center(d, 852, "YOU'RE WELCOME.", fb44, RED_DARK)
    center(d, 912, "I LIVE HERE NOW.", fb40, INK)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()
