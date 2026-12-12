# Decisions

A dated log of choices made for the site: who made them and why. `CLAUDE.md` says how the site works and how
to change it; this file keeps the reasons and the temporary states. Newest first. Dates come from the commit
that made the change.

When a decision is reversed or no longer applies, delete its entry (git history keeps it) or replace it with a new,
dated one. Entries marked **(temporary)** describe a state that should end; check them first when pruning.

## 2026-12-07

- **(temporary) Every tote is sold out.** The "Available now" heading and grid and the header's price pill were
  removed from `totes.html`; the page goes from the reserve note straight to the "Sold out" grid. On the home page the
  totes callout went `dull` ("Sold out · Totes are refilling soon") and moved below the workshops one. When stock is
  back, decide with the owner which callout goes first.

## 2026-11-30

- **Totes split into "Available now" and "Sold out" grids.** The owner asked for the split. The available grid is
  4 columns from 900px so the four totes then available sat on one row (the owner asked).
- **(temporary) "We're printing more" reserve note** between the tote grids, with a "Reserve on WhatsApp" button.
  Copy drafted by Claude from the owner's note. Remove it once the reprint is in stock.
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
- **Tote photo backdrop:** a pale tint of the strap colour (the owner chose "strap tint").
- **Background removal uses BiRefNet**: it handles cream canvas on white marble; u2net did not.
- **Raw photos are not kept** in the repo; the owner deletes them after processing.
- **Each page is self-contained** (CSS duplicated, not shared): deliberate for a site this small.
