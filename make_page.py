"""Draw the 1024x1024 front page for 27 November 2026 (build-time tool, kept for review)."""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (244, 241, 234)
INK = (20, 17, 15)
RED = (155, 34, 38)
GREY = (92, 86, 79)
RULE = (205, 198, 189)

SERIF_BOLD = ["C:/Windows/Fonts/georgiab.ttf", "C:/Windows/Fonts/timesbd.ttf"]
SERIF = ["C:/Windows/Fonts/georgia.ttf", "C:/Windows/Fonts/times.ttf"]
SANS = ["C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"]


def load(paths, size):
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


F_MAST = load(SERIF_BOLD, 100)
F_DATE = load(SANS, 32)
F_KICK = load(SANS, 24)
F_TAG = load(SANS, 16)
F_LEAD = load(SERIF_BOLD, 50)
F_LEAD_SUB = load(SANS, 23)
F_FOOT = load(SANS, 17)


def wrap(draw, s, font, width):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, width, head, sub, head_size, sub_size, head_font, sub_font):
    for line in wrap(draw, head, head_font, width):
        draw.text((x, y), line, font=head_font, fill=INK)
        y += head_size + 5
    y += 3
    for line in wrap(draw, sub, sub_font, width):
        draw.text((x, y), line, font=sub_font, fill=GREY)
        y += sub_size + 6
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 52

d.rectangle([0, 0, W, 12], fill=RED)

# --- masthead ---
d.text((M, 30), "THE WORLD", font=F_MAST, fill=INK)
d.text((M, 140), "FRIDAY 27 NOVEMBER 2026", font=F_DATE, fill=RED)
d.text((M, 180), "one day · ten stories · one page", font=F_KICK, fill=GREY)
d.line([M, 216, W - M, 216], fill=INK, width=3)
d.line([M, 222, W - M, 222], fill=INK, width=1)

# --- lead story ---
d.text((M, 238), "LEAD", font=F_TAG, fill=RED)
block(d, M, 260, W - 2 * M,
      "Two Italians killed in a Kuwait drone strike",
      "Rheinmetall technicians. Kuwait and Italy blame Iran; Tehran denies it and offers a joint investigation.",
      50, 23, F_LEAD, F_LEAD_SUB)
d.line([M, 442, W - M, 442], fill=INK, width=2)

# --- grid: three rows of three ---
col_w = (W - 2 * M - 2 * 24) // 3
F_HEAD = load(SERIF_BOLD, 26)
F_SUB = load(SANS, 18)
rows = [
    [("Saudi-led coalition: 50 Houthi targets hit", "Sanaa, Al Hudaydah and Saada."),
     ("Trump: victory over Iran \u201cat hand\u201d", "He urges Tehran to reach a deal."),
     ("Gaza: Hamas weighs its response", "Israeli strikes widen.")],
    [("EU budget talks stall in Brussels", "Ukraine aid and the \u20ac45bn loan undecided."),
     ("De Cos picked as the next ECB president", "Leaders end a long night early."),
     ("Partners reject the new US tariff case", "New duties on China risk the truce.")],
    [("North Korea said to halt aid to Russia", "Trump presses Putin to end it."),
     ("Zelenskyy warns of a major attack", "Storms delay 2,200+ US flights."),
     ("Congo Ebola cases pass 12,000", "Fighting blocks the convoys.")],
]
row_tops = [460, 606, 752]
for top, row in zip(row_tops, rows):
    for i, (head, sub) in enumerate(row):
        x = M + i * (col_w + 24)
        block(d, x, top, col_w, head, sub, 26, 18, F_HEAD, F_SUB)
        if i:
            d.line([x - 12, top, x - 12, top + 140], fill=RULE, width=1)

# --- source band ---
d.line([M, 916, W - M, 916], fill=INK, width=2)
d.rectangle([M, 926, M + 8, 986], fill=RED)
d.text((M + 20, 928), "Verbatim from 27 Nov briefings: Anadolu, AP, Reuters, WSJ.", font=F_FOOT, fill=GREY)
d.text((M + 20, 952), "50 Houthi targets · 2,200+ US flights delayed · 12,000 Ebola cases.", font=F_FOOT, fill=INK)
d.text((M + 20, 974), "Every line dated. Nothing undated enters the page.", font=F_FOOT, fill=GREY)

img.save("page.png", "PNG", optimize=True)
print("wrote page.png", img.size)
