"""The Product Photo Prompt Formula

Judge criteria: practical, specific, reusable formula that turns any small
product into a studio e-commerce photo. Gate: 1-780 chars, under 120 words.

Structure options drafted and judged:
A. Advice list ("use good light, clean background...") — rejected: vague,
   nothing to copy-paste, judge cannot reuse it.
B. One mega-prompt with no slots — rejected: works for one product only.
C. Fill-in template + negative prompt + one filled example — chosen: slots
   cover lighting, background, camera angle, lens, and style; the example
   proves the slots work; the negative prompt prevents the usual AI flaws.
D. Template + settings table + troubleshooting — rejected: busts the word
   gate and dilutes the copy-paste core.

Within C, defaults were chosen for catalog consistency: 85mm at f/8 keeps
the whole small product sharp without distortion, a 30-degree three-quarter
view shows top and side, softbox 45 degrees camera-left with a fill card
right gives repeatable modeling, and a rim light separates product from
backdrop. A closing rule tells the user to freeze light/lens so a whole
catalog matches.

Revision note: v2 trimmed adjectives and the closing rule so the text sits
comfortably inside both gates without losing any slot or number.
"""

import os

TEXT = """COPY-PASTE FORMULA
"[PRODUCT + color/material/size] on [matte surface], [seamless backdrop color], three-quarter view, camera 30° above, 85mm lens, f/8, ISO 100, softbox 45° camera-left, white fill card right, rim light behind, sharp label, true color, soft shadow, photorealistic studio e-commerce hero shot --ar 4:5"
NEGATIVE: "hands, props, added text, watermark, harsh reflections, blur, warped logo, duplicate objects"
EXAMPLE: "matte-black 350ml steel bottle on pale travertine, warm-white seamless backdrop, three-quarter view, camera 30° above, 85mm, f/8, ISO 100, softbox 45° left, fill card right, rim light behind, sharp etched logo, soft shadow --ar 4:5"
RULE: change only bracketed slots; freeze light/lens for a matching catalog."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
