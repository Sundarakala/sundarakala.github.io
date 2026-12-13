# Sundarakala website: notes for Claude

Static site for Sundarakala, a Madras (Chennai) folk-art studio run by the artist Prasannavika.
Hosted on GitHub Pages at https://sundarakala.com (see `CNAME`). There is no build step, framework or backend:
plain HTML files with inline CSS and a little inline JS. Pushing to `master` deploys.

## Files

- `index.html`: landing page. A brand card (logo, wordmark, bio, WhatsApp + Instagram buttons) and
  two callouts, wrapped in `.callouts`: the totes one (links to `totes.html`) and "Private workshops" (links to
  `workshops.html`). The brand card also holds a "From the founder" note (`.note`): Prasannavika's story in the
  first person, from the artist's own text, signed "— Prasannavika". The totes callout has two states. In stock: tag "Now available", title "Hand-illustrated totes are here",
  sub-line with the design count and price. All sold out: `class="callout dull"` (greyscale thumbs, muted tag and border,
  beige shadow instead of red), "Sold out · Totes are refilling soon". From 1100px `main` becomes two columns: the brand card on the
  left, the callouts stacked on the right under a small "Offerings" label, top-aligned and sticky. Below 1100px everything stacks with
  the callouts above the card (narrower widths made the card's buttons wrap). New offerings go into `.callouts`.
- `totes.html`: the tote shop. One static card per design with colour dots for its bags, WhatsApp "buy" links,
  sold-out styling, and a `<dialog>` lightbox.
- `commissions.html`: commissioned work. A strip of 5 photos of owners holding their pieces, a 3-cell bar of jump links,
  then "Original artworks" (three numbered points: theme, colours, frame, and a gallery of 12), "Hand-painted
  nameplates" (3), and "Prints" as a maroon callout like the workshops' corporate one (₹700 – ₹3,000, catalog on
  WhatsApp). See "Commissions" below. Not linked from the home page or in `sitemap.xml` yet: the artist is reviewing it.
- `workshops.html`: workshop listing (4 cards, one per art form, each with two options and their own WhatsApp "Book" links),
  a photo strip and testimonials.
- `assets/workshops/<slug>-640.jpg` (640×800): portrait workshop photos, centre-cropped to 4:5. Only this size:
  the tiles are at most ~200px wide. Landscape group photos are `<slug>-1000.jpg` (1000×750, the full 4:3 frame):
  CSS crops them per layout, with an inline `object-position` to keep faces in view. Raw photos are not kept.
- `assets/logo.png`: lotus logo, also the favicon and OG image.
- `assets/autography-wordmark.woff2`: a subset of the licensed Autography font with only the "Sundarakala" glyphs.
  Use it **only** for the wordmark. The full `assets/Autography.otf` is gitignored and must never be committed.
- `assets/totes/shop/<design>-<bag>-<strap>.jpg` (1200×1500) and `…-640.jpg` (640×800): processed tote photos
  (Mithila Muse's two keep their older `<design>-<bag>` slugs).
- `tools/tote_photos.py`: the photo pipeline (see below).
- `assets/og-totes.jpg`, `assets/og-workshops.jpg` (1200×630): link-preview images (`og:image`) for those pages.
  Each is a 2×2 photo collage with the logo and wordmark in the centre, made by
  `uv run tools/og_collage.py OUT.jpg TL TR BL BR` (photos are centre-cropped). Totes should show available totes
  (currently mayur-cream-mustard, kali-navy-mustard, rangoli-bloom-navy-blue, tree-of-life-cream-green). Workshops use
  mandala-colour, madhubani-colour-fish, tree-of-life-leaves, madhubani-colour-smile. Regenerate when those
  totes sell out or the photos change. WhatsApp and others cache previews, so a change can take a while to show.
- SEO: `robots.txt`, `sitemap.xml` (add any new page to it) and, in each page's `<head>`, a `<link rel="canonical">`
  and a JSON-LD block: `LocalBusiness` on the home page, one `ProductGroup` per tote design (a variant per colour) in `totes.html`, one `Course` per
  workshop option in `workshops.html`. The JSON-LD repeats names, prices, lengths and availability from the cards,
  so **change both together**. Titles, descriptions and one visible line per page say "Chennai" as well as "Madras":
  people search for Chennai, the brand voice stays Madras. Don't mark testimonials up as reviews.
- `assets/og-home.jpg`: the home page's link preview, from the same collage tool (mandala-colour, mayur-cream-mustard,
  kali-navy-mustard, madhubani-colour-smile). Keep its two totes in step with `og-totes.jpg`.
- Analytics: GoatCounter (`https://sundarakala.goatcounter.com`). Each page has its `count.js` script tag just
  before `</body>`. Add it to any new page.
- `_config.yml`: keeps `README.md`, `CLAUDE.md`, `DECISIONS.md` and `tools/` off the published site. GitHub Pages runs Jekyll,
  so add any new non-site files to its `exclude` list.
- `DESIGN_BRIEF.md`, `brief.txt`, `INFORMATION.md`: brand and design brief, the About text, and the artist's own write-up of the studio, herself and each offering. **Gitignored** and local only;
  read them for tone and brand context.
- `DECISIONS.md`: dated log of decisions (who made them, why) and of temporary states such as "everything is
  sold out". This file says how things are and how to change them; put the why and anything time-bound there,
  with a date, so it can be pruned. Read it before changing something the owner chose.

## Design system (keep consistent)

- **Light mode only.** Never add a dark theme.
- Colour tokens are on `:root` in each page: `--cream #FBF6EE` (page), `--card #FDFAF3`, `--ink #1a1310`,
  `--body #4a3d33`, `--muted #6b5d4d`, `--red #C00A0D`, `--red-dark #AC0A0D`.
- Type: **Spectral** (Google Fonts) for everything, and **Autography** for the red "Sundarakala" wordmark only.
  Small labels: 11px, uppercase, `letter-spacing: .28em`, muted.
- Motifs: a 2px red rule plus a 7px "ticks" rule (repeating-gradient) at the top and bottom of the page; 1.5px ink
  borders on cards; pill buttons (`border-radius: 999px`); a short 54×2px red divider.
- Mobile first: the audience comes from Instagram. Use a 16px side gutter and no horizontal scroll at 375px.
- Each page is self-contained (its CSS is duplicated, not shared). That's deliberate.

## Totes (`totes.html`)

- Price **₹1,499 including shipping** for every tote. The header's price pill
  (`<p class="price-note"><b>₹1,499</b> each · shipping included</p>`) goes right after the lede.
- **One card per design** (`<article class="product" id="<design>">`), not one per bag: a design comes in many
  bag × strap combinations (wave 2 had 63 bags across 15 designs). Cards sit in **two sections**, each an
  `<h2 class="section-label">` over a `<section class="grid …">`: "New designs" (`.grid.new`: designs new in the latest
  wave, 3 across from 900px so they show bigger) and "Back again" (`.grid.returning`: every other design, 4 across from
  900px and 5 from 1100px, with fully sold-out designs last). Both are 2 columns on phones, to keep the page short.
  Size each grid so its rows fill. When the next wave arrives, move the current new designs into "Back again".
- Each card has a row of **colour dots**, one `<button class="swatch <bag> <strap>">` per bag, with `data-slug`
  (the photo slug) and `data-colour` (`Cream, mustard straps`). The dot shows the strap colour above the bag colour;
  colours are CSS classes in `totes.html` (`.swatch.cream`, `.swatch.mustard`, …). Order: cream bags first, then
  navy, straps in the order green, blue, pink, red, mustard, black, grey, mauve. JS makes a dot swap the card's photo,
  colour line and WhatsApp link. The static HTML (photo, `.variant` line, buy link, `aria-pressed="true"`) shows the
  first dot, for when JS doesn't run.
- WhatsApp number: `919840288010`. Buy link: `https://wa.me/919840288010?text=<urlencoded>`, with the message
  `Hey, I'd like to buy the <Name> tote (<Bag>, <strap> straps)`.
- **One of each:** every bag is a single piece. **When one sells:** add `sold` to its swatch's class and
  ` (sold out)` to its `aria-label`, and set that variant's `availability` to `OutOfStock` in the JSON-LD.
  JS then opens the card on its first colour that isn't sold. A sold dot is crossed out; picking it greys the
  photo, adds the "Sold out" banner and disables the buy button. When **every** colour of a design is sold, also add
  `sold-out` to the `<article>` (so it looks right without JS) and move the card to the end of "Back again".
- **When nothing is available:** put back the reserve note (`<aside class="reserve">`, CSS kept, markup in git
  history) above the grid if a reprint is coming, drop the price pill, and switch the home page's totes callout to
  its sold-out state (see `index.html` above).
- The lightbox is a native `<dialog>`. It opens on the colour showing in the card; its arrows (and swipe, and the
  arrow keys) step through that design's colours and keep the card in step. Esc closes it and focus goes back to the
  card. Without JS, the photo link opens the image.
- JSON-LD: one `ProductGroup` per design (`productGroupID` = the card's `id`), with one `Product` in `hasVariant` per
  colour. Change both together.
- **Renaming a design:** update the `<h2 class="name">`, the image `alt`, the static buy link's message, and the
  JSON-LD names. File slugs can stay as they are.

### Adding totes

1. Get the raw photos. Wave 2 was shot top-down on white marble at 3000×4000 (the tool scales them down first).
2. Write a file with one `PHOTO<TAB>SLUG` line per bag, slug `<design>-<cream|navy>-<strap>` (strap colours are
   listed in `STRAPS` in the tool; add a new one there **and** a `.swatch.<colour>` rule in `totes.html`). Then run
   from the repo root:
   `uv run tools/tote_photos.py --batch FILE` (or `uv run tools/tote_photos.py PHOTO SLUG [PHOTO SLUG ...]`)
   This removes the background (rembg + **BiRefNet**), colour-corrects, centres the tote on a 4:5 canvas tinted
   with a pale wash of its strap colour, writes both sizes to `assets/totes/shop/`, and prints a swatch `<button>`
   per photo. The first run downloads a ~1 GB model. 63 photos take about 10 minutes.
3. Paste the swatches into the design's card (or copy a card for a new design into "New designs"), add the variants to the JSON-LD,
   and update the design count on the home page's totes callout.
4. Look at the output images before committing (a contact sheet is quickest). If a tote has a lot of white close
   to the floor colour, check the edges at full size.
5. Don't commit raw photos. Delete photo files that no card uses any more.

## Workshops (`workshops.html`)

- All workshops are private, online or in person (Madras), up to 3 people, 2.5 hours a day.
- Above the cards, a "What to expect" section: three numbered points in `<ol class="expect">` (drawing alongside the
  artist, tailored to the group, a break from screens), from the artist's own write-up in `INFORMATION.md`. One column on phones, three from 720px.
- One card (`<article class="workshop">`) per art form, with the options as rows in `<ul class="levels">`.
  From 720px the card is two columns: the intro on the left, the options on the right. The 4 cards:
  - **Mandala** (Beginner, Intermediate): `class="workshop featured"`, like a SaaS "recommended" plan: a "Most popular" badge on the top edge, a red border with a red offset shadow, and solid red book buttons.
  - **Madhubani** (Line intensive · *Kachini*, Colour intensive · *Bharni*). Spell it **Kachini**.
    Motifs like the fish (machli) are mentioned in the descriptions.
  - **Tree of Life** (Beginner, Intermediate).
  - **Exploratory** (Patterns, Madhubani & Mandala fusion).
- 3-day (₹6,500 per person): Mandala · Intermediate, Tree of Life · Intermediate, Madhubani & Mandala fusion.
  Everything else is 2-day (₹4,500 per person).
- Book message: `Hey, I'd like to book the <Title> workshop`, where the title is `Art form · Option`, with the
  Madhubani style name in brackets ("Madhubani · Line intensive (Kachini)"). Exploratory options use the option
  name alone ("Patterns", "Madhubani & Mandala fusion").
- Below the grid, a "Corporate workshops" callout (`<aside class="corporate">`) links to WhatsApp with
  `Hey, I'd like to know about corporate workshops and pricing`. It is inverted to stand apart: a deep maroon
  background (`#7A0608`, not the brand red), cream text and a solid cream button with red text. It has no price.
- Testimonials come from a feedback form export, `testimonials.csv` (gitignored: it has phone numbers; deleted
  after use, so ask the owner for a fresh export). Only use people who answered "Yes, with my name"; people who answered "Yes, anonymously" get no caption at all
  (never the word "Anonymous"), and "No, just for your internal consumption" means leave them out. The quotes are lightly edited
  (typos, the brand name spelled right) and sit in a masonry of CSS columns (1 / 2 from 720px / 3 from 980px).
  The key phrase in each is wrapped in `<mark>` for a yellow highlighter look. Keep one
  short highlight per quote. The first quote is `class="quote featured"`: it spans every column (`column-span: all`)
  in bigger type, so the other 12 split evenly (4/4/4, 6/6). They are ordered so the column bottoms line up at both
  2 and 3 columns: no card left hanging below the rest. After adding or removing a quote, check the bottoms again
  and reorder (or feature one) to fix it.
- Put new raw workshop photos in `workshop-images/` (gitignored) while processing.
- "Made in this workshop": under each art form's description, a `<figure class="made">` with a row of up to 4
  square thumbnails of students' work (process shots are fine). Files: `assets/workshops/work/<artform>-N-240.jpg`
  (240×240 square crop centred on the artwork; tiles show at ~70–85px) linking to `<artform>-N-1200.jpg` (the full uncropped photo, 1200px long
  edge). Tapping opens a `<dialog>` lightbox, styled like the totes one; the arrows step through that card's photos only.
- Photo strip: a scroll-snap row on phones, a 5-column grid from 720px. 12 photos: 9 portrait tiles and 3
  landscape `<li class="wide">` tiles. A wide tile spans 2 columns on the grid and the full screen width on phones,
  at the same height as the portraits. The grid has 3 rows of 5 units, with one wide tile per row in a zigzag
  (columns 2–3, 4–5, 2–3). Keep the art forms mixed. One person can be in more than one photo if the photos come
  from different workshops. Don't use two photos of the same person from the same workshop.

## Commissions (`commissions.html`)

- Gallery tiles are square cards (4:3 for nameplates) with the painting shown whole (`object-fit: contain`) and a
  `drop-shadow` that follows the painting. 2 / 3 / 4 across (12 pieces fill every row); nameplates 3 across from 720px.
  Keep the gallery count a multiple of 12, or check the rows. Each gallery is its own lightbox set (`data-label`
  gives the caption's small label; the title is the first text of the `<figcaption>`).
- Files: `assets/commissions/<slug>-640.jpg` (640px wide, natural aspect, cropped to the paper) and `<slug>-1600.jpg`
  (long edge up to 1600px: some sources are smaller) for the lightbox; owner photos `owner-<slug>-640.jpg` (640×800).
  Crop away the table or bedsheet around the paper. Raw photos go in `commission-images/` (gitignored).
- WhatsApp messages: `Hey, I'd like to commission an original artwork`, `Hey, I'd like a hand-painted nameplate`,
  `Hey, I'd like to see the current prints catalog`, `Hey, I'd like to know more about commissions`.
- JSON-LD: one `Service` per offering; the prints one carries the price range. Change both together.
- `assets/og-commissions.jpg`: kali, nameplate-cafe, kalash-shankh, parrots.

## Working conventions

- Python: always use `uv` (scripts carry inline `# /// script` dependencies).
- In this shell, `rm` is aliased to `rm -i` and will hang on a prompt. Use `/bin/rm`.
- Preview: `open <file>.html`. Screenshots: headless Chrome,
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --virtual-time-budget=4000 --window-size=1280,1000 --screenshot=out.png file://$PWD/totes.html`.
  Headless Chrome won't go narrower than about 500px, so for phone width put the page in a
  `<iframe style="width:390px">` inside a scratch HTML file and add `--allow-file-access-from-files`.
- Write HTML the user will look at into the repo, not a scratch directory, and don't publish it as a claude.ai artifact.
- **Commit and push only when asked.** The owner asks for each one explicitly. Work directly on `master`.
