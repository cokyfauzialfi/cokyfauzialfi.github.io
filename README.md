# Alir price page, v10 (v9 with US dollar checkout paused)

v10, 5 December 2026: paying in US dollars is paused while the Visa and Mastercard issues are sorted out. Both pages
show rupiah prices; the "US dollars" button is greyed out and marked "paused"; a note under the plans and the FAQ
answer "Can I pay from outside Indonesia?" ask buyers abroad to email. Rupiah checkout works as before.

**To turn US dollar checkout back on:** open `src/gen.py`, change `USD_CHECKOUT = False` to `USD_CHECKOUT = True`
(near the top), then run `python src/gen.py`. The pages come back as in v9, with the rupiah links below.

Also 5 December 2026: the six rupiah checkout links on Mayar (dr-coky.myr.id) are in `src/page.js` (`idr`), so the
order buttons open Mayar instead of an email. A checkout opens in a new tab, so the price page stays open behind it
(screen readers hear "opens in a new tab"); an email order opens as before. The `usd` links are still empty: add them there before switching US
dollars back on, or those buttons fall back to an email order.

---

v9 notes follow.

v9 is the v8 page after a full review with the better-interface skills (jakubkrehel/skills). The review, its
findings and what changed are in `REVIEW.md`; `src/fix9_css.py` is the one-off script that applied the CSS changes.

Update, 20 November 2026: the hero now leads with the problem ("Your diagram says 412. Your Methods say 421."),
the line under it names the product and the audience, and the second section is retitled "One set of counts, checked
at every stage".

Pages:

- `index.html` (English, prices in US dollars first) and `index.id.html` (Bahasa Indonesia, prices in rupiah first)
- `terms.html`, `terms.id.html`, `privacy.html`, `privacy.id.html`, built from docs/TERMS-AND-PRIVACY-DRAFT.md
- `404.html`, a branded "page not found" in both languages (most hosts use a file with this name automatically)

Keep `brand/`, `shots/` and `fonts/` next to the pages. Fonts are Geist and Geist Mono (SIL Open Font License),
served from this folder, so the page makes no requests to other sites.

## Before you publish

1. `src/page.js`, top: add the Mayar checkout links (`idr` and `usd`, `full` and `key` for each plan). A link left
   empty turns its button into an email order.
2. `src/terms.html` and `src/privacy.html`: fill in the parts marked `{{...}}` (liability, support, governing law,
   how long data is kept).
3. Testimonials: none were invented. When real users agree to be named, add their quotes in the proof section of
   `src/page.html` (look for the `{{testimonial}}` note).

## Rebuild

    python src/gen.py

Text lives in `src/page.html` as `[[English||Indonesia]]`; the lists (benefits, steps, comparison, plans, FAQ) are in
`src/gen.py`; styles in `src/page.css`; the script in `src/page.js`.
