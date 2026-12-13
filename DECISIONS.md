# Decisions

A dated log of choices made for the site: who made them and why. `CLAUDE.md` says how the site works and how
to change it; this file keeps the reasons and the temporary states. Newest first. Dates come from the commit
that made the change.

When a decision is reversed or no longer applies, delete its entry (git history keeps it) or replace it with a new,
dated one. Entries marked **(temporary)** describe a state that should end; check them first when pruning.


## 2026-12-13

- **Commissions page** built from the artist's write-up and her photos (35 sent; 12 originals, 3 nameplates and 5
  photos of owners used). Left out: the Great Wave copies (not folk art), the Frida close-up, duplicate shots.
- **Piece titles and style labels** ("Banyan", "Twin circles", "City cats", "The café", …) were chosen by Claude as
  placeholders; the owner may rename them.
- **No prices for originals or nameplates**: the artist gave none. Prints are ₹700 – ₹3,000 (her figures), with no
  print photos yet.
- **Unlisted until the artist approves**: not linked from the home page and not in the sitemap. Once approved, add a
  "Commissions" callout to `.callouts` on the home page and the page to `sitemap.xml`.
- **Owner photos and names on nameplates** are shown as the artist sent them; confirm the people are happy to be on the site.
## 2026-12-12

- **Workshops page uses the artist's own text** (`INFORMATION.md`): the lede now opens with "Draw along with a friend,
  or find a quiet space to reconnect with your inner child", and a "What to expect" section sits above the cards.
  Edited down by Claude; the owner may reword it.
- **Home page uses the artist's own text** (`INFORMATION.md`): her story (banking years, the 2018 leap) as a signed
  "From the founder" note inside the brand card, edited down by Claude. The owner picked this over a letter-style page
  and a three-section page, because a separate "Meet the artist" section made the page feel disjointed. The "Workshops,
  commissions, prints & merch — just say hello" line was dropped with it. Art therapy is left out until the owner says it can be public.
- **No commissions callout on the home page yet** (the owner): commissions and prints will be worked on later.
- **Tote wave 2: one card per design, with colour dots.** 63 bags across 15 designs, each bag one of a kind
  (cream or navy, in up to 7 strap colours). One card per bag would have meant a very long page, which the owner
  flagged; the owner chose a card per design with colour dots over a per-card carousel or a row per design.
  The grid is 2 columns on phones for the same reason.
- **The reserve note and the "Sold out" grid were dropped** (the owner's call). Mithila Muse, the only design
  not in this wave, stays as one greyed-out card at the end.
- **Six new designs named by Claude as placeholders:** Mayur (full peacock), Peacock Fan (the close-up crop), Rangoli
  Bloom (red-orange square mandala), Fish Weave (black-and-white fish grid), Ink Tree (black-and-white tree), Twin
  Peacocks (pair of peacocks on red). The owner may rename them. They sit in a separate "New designs" section above "Back again" (the owner asked to
  separate new from old), until the next wave.
- **Smaller buy button:** a compact pill sized to its text instead of a full-width button (the owner asked).
- **Totes callout back on top** of the home page, above workshops, now that totes are in stock (the owner).

## 2026-11-30

- **Workshop lengths:** Madhubani · Colour intensive is 2 days; the Madhubani & Mandala fusion is 3 days (the owner's call).
- **"Chennai" alongside "Madras"** in titles, descriptions and one visible line per page: people search for Chennai,
  the brand voice stays Madras. Testimonials are deliberately not marked up as reviews.
- **Testimonials:** people who answered "Yes, anonymously" get no caption at all; the owner didn't want the word
  "Anonymous". The owner disliked one card hanging below the rest, hence the rule that the column bottoms line up.
  Highlighted key phrases are modelled on basecamp.com.
- **"Made in this workshop" photos:** process shots are fine (the owner said).

## 2026-11-27

- **Workshops cut from 8 cards to 4**, one per art form (the owner). There is no separate Machli workshop any more;
  the fish motif is mentioned in the Madhubani descriptions.
- **Mandala is featured** ("Most popular", SaaS "recommended plan" styling): it is the most popular workshop.
- **Kachini** is the owner's spelling.
- **Corporate workshops callout** is deep maroon (`#7A0608`): the owner tried the brand red, but cream on it had
  too little contrast. No price: corporate pricing is on request. Copy drafted by Claude.
- **Workshop card descriptions and art-form intros** were drafted by Claude; the owner may rewrite them.
- **The workshops story poster** says "DM us to book", with no phone number.

## 2026-11-16

- **Tote names** (Mithila Muse, Golden Fish, Kali, …) were chosen by Claude as placeholders; the owner may rename them.
- **Tote photo backdrop:** a pale tint of the strap colour (the owner chose "strap tint"). Since wave 2 the tint
  comes from a fixed colour per strap name, because black, grey and mauve straps fooled the automatic pick.
- **Background removal uses BiRefNet**: it handles cream canvas on white marble; u2net did not.
- **Raw photos are not kept** in the repo; the owner deletes them after processing.
- **Each page is self-contained** (CSS duplicated, not shared): deliberate for a site this small.
