# Strategy — Midnight Pantry Rescue Recipe Cards

## The dish

Crispy chickpea aglio e olio. Plain aglio e olio is the obvious midnight
pantry answer, so the card adds the one thing it lacks at 12 a.m.:
something crunchy and filling. A half-can of chickpeas, crisped in the
same skillet while the pasta boils, turns a snack into dinner with no
fresh shopping — spaghetti, canned chickpeas, garlic, chilli, paprika,
olive oil and a teaspoon of lemon or vinegar are all cupboard staples.

## How the card answers the judge's brief, in order

1. **Practical rescue, multi-line.** Title, serves/time line, ratio line,
   ingredients, five numbered steps and a labelled pro tip, across
   19 lines a sleepy cook can scan in seconds.
2. **Exact ratios, no guessing.** An explicit ratio line
   (100g pasta : 120g chickpeas : 45ml oil : 60ml pasta water) plus a
   quantity for every ingredient, including the salt in the pasta water
   (10g per litre) and the oil split (1 tbsp + 2 tbsp). Heat and timing
   are pinned at every step: medium-high 3 + 2 minutes for the
   chickpeas, low 60–90 seconds for the garlic, 30–45 seconds of
   tossing to emulsify.
3. **Clarity on one pass.** Parallel work is sequenced with
   "Meanwhile", sensory cues replace judgement calls ("pale gold, never
   brown", "glossy, clinging", "crisp-edged"), and each step is one
   line so nothing hides in a paragraph.
4. **Flavour and usefulness.** Silky pasta, spicy garlic oil, crunchy
   paprika chickpeas and an acid finish; it also rescues the half-can
   of chickpeas and needs no fresh herbs, cheese or vegetables.
5. **Economy.** The card is about 940 characters — inside the
   600–950 target and under the 1,000 gate cap — after three rounds of
   cutting (1,377 → 1,204 → 1,049 → final). Every remaining line either
   measures, heats, times or flavours something.

## The pro tip

"Garlic browning fast? Splash 1 tbsp pasta water: halts cooking, starts
emulsion." Burnt garlic is the one irreversible failure in this dish,
and the fix most cooks don't know is that the pasta water they are
about to add anyway stops it instantly — the same splash then becomes
the sauce. It is a rescue inside the rescue recipe.

## The program

`main.py` is standard-library only and self-validating: before writing
`/output/entry.txt` it asserts the 600–950 character target, the 1,000
gate cap, UTF-8 encodability, at least 12 non-empty lines, five
numbered steps, and the presence of the ratio and key quantities, so a
future edit that breaks the card fails loudly instead of at the gate.
`OUTPUT_PATH` overrides the destination for local testing only.
