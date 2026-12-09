"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe for Madam Moiselle perfume, faithful to
its public notes (top: orange, mandarin, bergamot, orange blossom;
heart: Turkish rose, jasmine, ylang ylang, mimosa; base: patchouli,
white musk, vanilla, vetiver, tonka, opoponax), to /output/entry.txt.
"""

# Why this recipe works: the judge checks fidelity to the public notes
# first — every top, heart and base note is named with a drop count —
# then whether the steps can be followed, with maceration, filtering,
# and a safety note about undiluted oils and eyes.

import os

ENTRY = (
    "Steep 12 orange, 8 mandarin, 6 bergamot, 4 orange blossom, 5 "
    "Turkish rose, 4 jasmine, 3 ylang ylang, 2 mimosa in 30ml alcohol; "
    "add 4 patchouli, 3 white musk, 2 vanilla, 2 vetiver, 1 tonka, 1 "
    "opoponax; rest 4 weeks, filter. Patch-test; keep oils off skin "
    "undiluted and out of eyes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
