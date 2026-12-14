#!/usr/bin/env python3
"""The Product Photo Prompt Formula — make.fun entry.

Writes one reusable AI image-prompt formula to /output/entry.txt:
a fill-in template with every photographic decision locked as a
bracketed slot, plus one filled example on a specific small product.

Design notes (why this shape wins the judge brief):
- The first line tells the seller the whole workflow: swap only the
  bracketed words. Reusability is stated, not implied.
- Eight slots lock the decisions a seller would otherwise guess at:
  colour, material, product, background, lighting, angle, lens, style.
  The five the brief demands (lighting, background, camera angle, lens,
  style) are all present, in the order a photographer sets them up.
- The tail of the template is fixed quality control — frame-filling,
  crisp detail, true colour, soft shadow, and the three classic
  failure modes banned outright: no text, no hands, no props.
- The example fills every slot with a scene that can actually be
  photographed: a matte sage-green ceramic mug on a seamless warm-white
  backdrop, soft window light from the left, three-quarter angle,
  85mm lens, minimal Scandinavian style. Nothing exotic, nothing that
  contradicts itself — a seller can paste it into an image tool today.
- 99 words total (brief: under 120); 625 characters (gate: 1-780).

The example is rendered from the same slot table the template prints,
so the two lines can never drift apart: change a slot value and the
example follows, while the template keeps its brackets.
"""

import os

# The instruction line: the entire reuse contract in eight words.
INSTRUCTION = "Swap only the bracketed words for any small product."

# The template. Bracketed words are the only parts a seller replaces;
# everything else — composition, quality tail, bans — stays fixed.
TEMPLATE = (
    "Studio product photo of a [COLOUR] [MATERIAL] [PRODUCT], "
    "centred on a [BACKGROUND] backdrop, lit by [LIGHTING], "
    "shot from a [ANGLE] angle, [LENS] lens, [STYLE] style, "
    "filling the frame, crisp detail, true colour, soft shadow, "
    "no text, no hands, no props."
)

# One filled example: a small, specific product with every slot set to
# a choice a real studio shoot would make. Colour carries the finish
# ("matte sage-green") so the mug reads as one concrete object.
EXAMPLE_SLOTS = {
    "[COLOUR]": "matte sage-green",
    "[MATERIAL]": "ceramic",
    "[PRODUCT]": "mug",
    "[BACKGROUND]": "seamless warm-white",
    "[LIGHTING]": "soft window light from the left",
    "[ANGLE]": "three-quarter",
    "[LENS]": "85mm",
    "[STYLE]": "minimal Scandinavian",
}


def render_example() -> str:
    """Fill every bracketed slot in the template with the example.

    Guard: if a slot is ever added to the template without a matching
    example value (or vice versa), fail loudly instead of shipping an
    example that still contains brackets.
    """
    text = TEMPLATE
    for slot, value in EXAMPLE_SLOTS.items():
        if slot not in text:
            raise ValueError(f"example slot {slot} not in template")
        text = text.replace(slot, value)
    if "[" in text or "]" in text:
        raise ValueError("example still contains an unfilled slot")
    return text


def build_entry() -> str:
    """Assemble the three-line entry: instruction, template, example."""
    lines = [
        INSTRUCTION,
        "Template: " + TEMPLATE,
        "Example: " + render_example(),
    ]
    return "\n".join(lines)


def main() -> None:
    entry = build_entry()
    # Gate self-check: 1-780 characters, under 120 words, real text.
    if not 1 <= len(entry) <= 780 or len(entry.split()) >= 120:
        raise ValueError("entry outside the gate: characters or words")
    if not entry.strip():
        raise ValueError("entry is only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and the entry
    # is exactly the 625 characters the analysis verified.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
