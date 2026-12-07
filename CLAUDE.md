# Sundarakala website: notes for Claude

Static site for Sundarakala, a Madras (Chennai) folk-art studio run by the artist Prasannavika.
Hosted on GitHub Pages at https://sundarakala.com (see `CNAME`). There is no build step, framework or backend:
plain HTML files with inline CSS and a little inline JS. Pushing to `master` deploys.

## Files

- `index.html`: landing page. A brand card (logo, wordmark, bio, WhatsApp + Instagram buttons) and
  two callouts, wrapped in `.callouts`: "Private workshops" (links to `workshops.html`) and the totes one (links to
  `totes.html`). While every tote is sold out, the totes callout comes second, says "Sold out · Totes are refilling soon",
  and has `class="callout dull"` (greyscale thumbs, muted tag and border, beige shadow instead of red). When stock
  is back, remove `dull`, restore the "Now available" copy, and decide with the owner which callout goes first. From 1100px `main` becomes two columns: the brand card on the
  left, the callouts stacked on the right under a small "Offerings" label. Below 1100px everything stacks with
  the callouts above the card (narrower widths made the card's buttons wrap). New offerings go into `.callouts`.
- `totes.html`: the tote shop. Static product cards, WhatsApp "buy" links, sold-out styling, and a `<dialog>` lightbox.
- `workshops.html`: workshop listing (4 cards, one per art form, each with two options and their own WhatsApp "Book" links),
  a photo strip and testimonials.
- `assets/workshops/<slug>-640.jpg` (640×800): portrait workshop photos, centre-cropped to 4:5. Only this size:
  the tiles are at most ~200px wide. Landscape group photos are `<slug>-1000.jpg` (1000×750, the full 4:3 frame):
  CSS crops them per layout, with an inline `object-position` to keep faces in view. Raw photos are not kept.
- `assets/logo.png`: lotus logo, also the favicon and OG image.
- `assets/autography-wordmark.woff2`: a subset of the licensed Autography font with only the "Sundarakala" glyphs.
  Use it **only** for the wordmark. The full `assets/Autography.otf` is gitignored and must never be committed.
- `assets/totes/shop/<slug>.jpg` (1200×1500) and `<slug>-640.jpg` (640×800): processed tote photos.
- `tools/tote_photos.py`: the photo pipeline (see below).
- `assets/og-totes.jpg`, `assets/og-workshops.jpg` (1200×630): link-preview images (`og:image`) for those pages.
  Each is a 2×2 photo collage with the logo and wordmark in the centre, made by
  `uv run tools/og_collage.py OUT.jpg TL TR BL BR` (photos are centre-cropped). Totes use available totes
  (Mithila Muse · Cream, Tree of Life · Navy, Mithila Muse · Navy, Fish Pond · Cream). Workshops use
  mandala-colour, madhubani-colour-fish, tree-of-life-leaves, madhubani-colour-smile. Regenerate if those
  totes sell out or the photos change. WhatsApp and others cache previews, so a change can take a while to show.
- `posters/story-*.html` and `.png`: 1080×1920 Instagram/WhatsApp story posters (website launch, workshops).
  The HTML is the source; render with headless Chrome at `--window-size=1080,1920 --allow-file-access-from-files`.
  Keep content out of the top ~230px and bottom ~250px (story UI). The workshops one says "DM us to book", no phone number.
- SEO: `robots.txt`, `sitemap.xml` (add any new page to it) and, in each page's `<head>`, a `<link rel="canonical">`
  and a JSON-LD block: `LocalBusiness` on the home page, one `Product` per tote in `totes.html`, one `Course` per
  workshop option in `workshops.html`. The JSON-LD repeats names, prices, lengths and availability from the cards,
  so **change both together**. Titles, descriptions and one visible line per page say "Chennai" as well as "Madras":
  people search for Chennai, the brand voice stays Madras. Testimonials are deliberately not marked up as reviews.
- `assets/og-home.jpg`: the home page's link preview, from the same collage tool (mandala-colour, Mithila Muse · Cream,
  Tree of Life · Navy, madhubani-colour-smile).
- Analytics: GoatCounter (`https://sundarakala.goatcounter.com`). Each page has its `count.js` script tag just
  before `</body>`. Add it to any new page. Posters don't get it.
- `_config.yml`: keeps `README.md`, `CLAUDE.md`, `tools/` and `posters/` off the published site. GitHub Pages runs Jekyll,
  so add any new non-site files to its `exclude` list.
- `DESIGN_BRIEF.md`, `brief.txt`: brand and design brief plus the About text. **Gitignored** and local only;
  read them for tone and brand context.

## Design system (keep consistent)

- **Light mode only.** Never add a dark theme.
- Colour tokens are on `:root` in each page: `--cream #FBF6EE` (page), `--card #FDFAF3`, `--ink #1a1310`,
  `--body #4a3d33`, `--muted #6b5d4d`, `--red #C00A0D`, `--red-dark #AC0A0D`.
- Type: **Spectral** (Google Fonts) for everything, and **Autography** for the red "Sundarakala" wordmark only.
  Small labels: 11px, uppercase, `letter-spacing: .28em`, muted.
- Motifs: a 2px red rule plus a 7px "ticks" rule (repeating-gradient) at the top and bottom of the page; 1.5px ink
  borders on cards; pill buttons (`border-radius: 999px`); a short 54×2px red divider.
- Mobile first: the audience comes from Instagram. Use a 16px side gutter and no horizontal scroll at 375px.
- Each page is self-contained (its CSS is duplicated, not shared). That's deliberate for a two-page site.

## Totes (`totes.html`)

- Price **₹1,499 including shipping** for every tote.
- Card title format: **`Name · Colour`**. When one design has two cream versions, the strap colour goes into the
  colour ("Cream & Green").
- **Two grids:** "Available now" first, then a "Sold out" grid (the owner asked for the split). Each is a
  `<section class="grid">` under an `<h2 class="section-label">`. Within each grid, keep the colours of one design
  next to each other. The available grid (`.grid.available`) is 4 columns from 900px so the current four totes
  sit on one row (the owner asked); the sold-out grid stays at 3. Revisit the column count if the number of
  available totes changes. **As of 2026-12-07 every tote is sold out**, so the "Available now" heading and grid were
  removed; the page goes straight from the reserve note to the "Sold out" grid. The header's price pill
  (`<p class="price-note"><b>₹1,499</b> each · shipping included</p>`, after the lede) was removed too; its CSS is kept.
  Put them back when new stock arrives (the HTML comment at the top of `<main>` shows the grid markup).
- Between the two grids sits `<aside class="reserve">` ("We're printing more"): a note that a new batch is being
  printed, with a red "Reserve on WhatsApp" button (message: `Hey, I'd like to reserve a tote from the next batch`).
  Its copy was drafted by Claude from the owner's note. Remove it once the reprint is in stock.
- The current names (Mithila Muse, Golden Fish, Kali, …) were chosen by Claude as placeholders. The owner may
  rename them. To rename, update the `<h2 class="name">`, the image `alt`, **and** the WhatsApp message in that
  card. The file slug can stay as it is.
- WhatsApp number: `919840288010`. Buy link: `https://wa.me/919840288010?text=<urlencoded>`, with the message
  `Hey, I'd like to buy the <Name> · <Colour> tote`.
- **Sold out:** change `<article class="product">` to `<article class="product sold-out">`. CSS adds the diagonal
  banner, strikes through the price and greys the photo. JS turns the buy button into a disabled "Sold out"
  label. The lightbox picks it up automatically. Also **move the whole `<article>` into the "Sold out" grid**
  (the lightbox runs through both grids in DOM order). And set that tote's `availability` to `OutOfStock` in the
  JSON-LD block in the `<head>`.
- The lightbox is a native `<dialog>` built from the cards at runtime (photo `href` = full image, plus cloned
  name, price and buy button). It handles arrows, swipe and Esc, and focus goes back to the card on close.
  Without JS, the photo link still opens the image.

### Adding a new tote

1. Get the raw photo. Totes were shot top-down on a white marble floor, 960×1280.
2. Run from the repo root:
   `uv run tools/tote_photos.py PHOTO SLUG "Name" "Colour" [...more groups of 4]`
   This removes the background (rembg + **BiRefNet**, which handles cream canvas on white marble; u2net did not),
   colour-corrects, centres the tote on a 4:5 canvas tinted with its strap colour (the owner chose
   "strap tint"), writes both sizes to `assets/totes/shop/`, and prints the card HTML on stdout.
   The first run downloads a ~1 GB model.
3. Paste the card into the "Available now" grid, next to its sibling colour if that one is
   also available. Add a matching `Product` line to the JSON-LD block in the `<head>`. Update the "10 designs" count in the `index.html` callout if the number of designs changed.
4. Look at the output image before committing. If a tote has a lot of white close to the floor colour, check
   the edges at full size.

Raw photos are not kept in the repo; the owner deleted them after processing.

## Workshops (`workshops.html`)

- All workshops are private, online or in person (Madras), up to 3 people, 2.5 hours a day.
- One card (`<article class="workshop">`) per art form, with the options as rows in `<ul class="levels">`.
  From 720px the card is two columns: the intro on the left, the options on the right. The owner cut the list down
  from 8 separate cards to these 4:
  - **Mandala** (Beginner, Intermediate): the most popular, so it is `class="workshop featured"`, like a SaaS
    "recommended" plan: a "Most popular" badge on the top edge, a red border with a red offset shadow, and solid red book buttons.
  - **Madhubani** (Line intensive · *Kachini*, Colour intensive · *Bharni*). Spell it **Kachini** (the owner's spelling).
    Motifs like the fish (machli) are mentioned in the descriptions; there is no separate Machli workshop any more.
  - **Tree of Life** (Beginner, Intermediate).
  - **Exploratory** (Patterns, Madhubani & Mandala fusion). The fusion workshop is 3 days (the owner's call).
- 3-day (₹6,500 per person): Mandala · Intermediate, Tree of Life · Intermediate, Madhubani & Mandala fusion.
  Everything else is 2-day (₹4,500 per person).
- Book message: `Hey, I'd like to book the <Title> workshop`, where the title is `Art form · Option`, with the
  Madhubani style name in brackets ("Madhubani · Line intensive (Kachini)"). Exploratory options use the option
  name alone ("Patterns", "Madhubani & Mandala fusion").
- The card descriptions and art-form intros were drafted by Claude; the owner may rewrite them.
- Below the grid, a "Corporate workshops" callout (`<aside class="corporate">`) links to WhatsApp with
  `Hey, I'd like to know about corporate workshops and pricing`. It is inverted to stand apart: a deep maroon
  background (`#7A0608`), cream text and a solid cream button with red text. The owner tried the brand red, but
  cream on it had too little contrast. It has no price:
  corporate pricing is on request. Its copy was drafted by Claude.
- Testimonials come from a feedback form export, `testimonials.csv` (gitignored: it has phone numbers; deleted
  after use, so ask the owner for a fresh export). Only use people who answered "Yes, with my name"; people who answered "Yes, anonymously" get no caption at all
  (the owner didn't want the word "Anonymous"), and "No, just for your internal consumption" means leave them out. The quotes are lightly edited
  (typos, the brand name spelled right) and sit in a masonry of CSS columns (1 / 2 from 720px / 3 from 980px).
  The key phrase in each is wrapped in `<mark>` for a yellow highlighter look, like basecamp.com. Keep one
  short highlight per quote. The first quote is `class="quote featured"`: it spans every column (`column-span: all`)
  in bigger type, so the other 12 split evenly (4/4/4, 6/6). The owner disliked one card hanging below the rest,
  so the 12 are ordered so the column bottoms line up at both 2 and 3 columns. After adding or removing a quote,
  check the bottoms again and reorder (or feature one) to fix any card left hanging. Put new raw photos in `workshop-images/` (gitignored) while processing.
- "Made in this workshop": under each art form's description, a `<figure class="made">` with a row of 4 square
  thumbnails of students' work (process shots are fine, the owner said). Files: `assets/workshops/work/<artform>-N-240.jpg`
  (240×240 square crop centred on the artwork; tiles show at ~70–85px) linking to `<artform>-N-1200.jpg` (the full uncropped photo, 1200px long
  edge). Tapping opens a `<dialog>` lightbox, styled like the totes one; the arrows step through that card's photos only.
- Photo strip: a scroll-snap row on phones, a 5-column grid from 720px. 12 photos: 9 portrait tiles and 3
  landscape `<li class="wide">` tiles. A wide tile spans 2 columns on the grid and the full screen width on phones,
  at the same height as the portraits. The grid has 3 rows of 5 units, with one wide tile per row in a zigzag
  (columns 2–3, 4–5, 2–3). Keep the art forms mixed. One person can be in more than one photo if the photos come
  from different workshops. Don't use two photos of the same person from the same workshop.

## Working conventions

- Python: always use `uv` (scripts carry inline `# /// script` dependencies).
- In this shell, `rm` is aliased to `rm -i` and will hang on a prompt. Use `/bin/rm`.
- Preview: `open <file>.html`. Screenshots: headless Chrome,
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --virtual-time-budget=4000 --window-size=1280,1000 --screenshot=out.png file://$PWD/totes.html`.
  Headless Chrome won't go narrower than about 500px, so for phone width put the page in a
  `<iframe style="width:390px">` inside a scratch HTML file and add `--allow-file-access-from-files`.
- Write HTML the user will look at into the repo, not a scratch directory, and don't publish it as a claude.ai artifact.
- **Commit and push only when asked.** The owner asks for each one explicitly. Work directly on `master`.
