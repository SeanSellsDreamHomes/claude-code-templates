---
name: showing-prep
description: >
  Builds a print-ready showing/open-house packet for a property from just an address.
  Trigger on "prep showing folder for [address]", "showing packet", "open house prep",
  or any request to assemble showing materials for one or more addresses. Produces ONE
  combined, SYG-branded PDF sized for the Stephanie Younger Group bifold folder.
  Single address = single-property packet. Two or more addresses = numbered buyer tour.
---

# Showing Prep Folder

Sean Kincaid, buyer's agent, Stephanie Younger Group | Compass. This skill turns one
address into a complete, branded showing packet he prints and drops into an SYG bifold.

## Trigger phrase
- **"Prep showing folder for [address]"** → single-property mode
- **Two or more addresses** → tour mode (number the MLS sheets by showing order, add a
  route + itinerary page)

## One thing Sean hands over at run time
Claude cannot pull this — ask for it at the start, then proceed:
1. **MLS sheet PDF(s)** — Sean exports these from FlexMLS / Compass. In tour mode, he
   gives them in the order he wants to show the homes. There is no MLS API here; never
   try to generate or fake an MLS sheet.

There is no second pause. Market stats are now fully automated — see below.

## Everything else runs automatically (just the address)
- **Market stats** via web search: pulled from public market-data sources (Redfin Data
  Center, Zillow market overview, Realtor.com local trends) for the property's zip/
  neighborhood — median sale price, median $/sqft, avg days on market, inventory trend.
  Labeled **"Source: [Redfin/Zillow/Realtor.com] Data Center — public estimate, not
  appraisal-grade."** This is directional market color for a showing conversation, not a
  CMA. If Sean ever needs appraisal-grade numbers for a listing presentation or pricing
  strategy, that's a separate, deliberate pull from Altos/RPR — not part of this skill.
- **Neighborhood & lifestyle** via places/maps tools: schools, parks, dog parks,
  restaurants, bars, grocery, freeway access — each with distance/drive time **from the
  subject address**, not generic area lists.
- **Property intel** from public records (LA County Assessor, Redfin/Zillow): sale
  history, tax record, prior MLS listing history. Label these **"Public record — verify
  against title/MLS."**
- **Tour mode:** optimize/confirm the route, number stops 1…n, build an itinerary page
  with drive times and a map.
- **Proof of Success** page (static asset — always included).
- **Team evergreen inserts** (static — chosen by area, see below).
- Assembly + branding + merge to one PDF.

## Final build order  (this is Sean's spec — do not reorder)
1. **MLS sheet(s)** — first. Tour mode: numbered by showing order.
2. **Market Stats** — auto-pulled from public sources (Redfin/Zillow/Realtor.com), labeled.
3. **Neighborhood & Lifestyle** — schools, parks/dog parks, restaurants/bars/grocery, freeway + commute.
4. **Property Intel** — sale history, tax record, prior listing history.
5. **Team Marketing** — Buyer's Guide (+ Lulu's Place if Westchester-area), relevant inserts.
6. **Proof of Success** — LAST. It sits on the opposite side of the bifold.

Output: **one** print-ready PDF, US Letter portrait, named
`Showing Packet — [address] — [YYYY-MM-DD].pdf`. Keep it compact — this is paper going
into a folder, so no filler pages.

## Brand system  (every generated page must match — Sean checks this)
Proprietary SYG/Compass fonts aren't available here; the fonts below are close stand-ins.
If Sean supplies the official `.otf` files, drop them in `assets/` and update `@font-face`.

- **Logo:** `assets/syg_lockup.png` (stacked lockup) · `assets/syg_seal.png` (circular seal) ·
  `assets/syg_tagline.png` (official "Younger Look. Better Results." lockup, black art on transparent — use on the cover)
- **Page background:** WHITE (`#FFFFFF`). Sean prints these on white paper, so generated
  pages must be white — no ivory/cream flood fills. Keep large color areas minimal; the dark
  charcoal accent bars are fine (they print as black). Use high-contrast text: charcoal
  `#201C1A` for headings/primary, `#463F38` for secondary, `#524A40` for muted labels, and a
  deeper bronze `#6F5A36` (not light taupe) for eyebrows/accents so small text stays legible.
  These muted/bronze/disclaimer values were darkened after a physical print test — light taupe
  (e.g. `#a89f91`, `#8A7355`) washes out on Sean's printer, so keep small text at these depths.
- **Colors:** charcoal `#201C1A` · white page `#FFFFFF` · bronze accent `#6F5A36` · gold `#9C7723` (stars/rules) · card border `#D6CCBA`
- **Type:** display serif = **Cormorant** (`assets/Cormorant-*.ttf`, stands in for Canela/Ogg) ·
  script accent = **Pinyon Script** (`assets/PinyonScript-Regular.ttf`) ·
  body = **Inter** (`assets/Inter-*.ttf`, stands in for Founders Grotesk)
- **Design cues from their guides:** centered serif headlines with one word in the script
  face; ALL-CAPS letter-spaced sans for eyebrows/labels; thin taupe hairline rules;
  charcoal stat bars with ivory numerals. See `inserts/` for reference.
- **Tagline:** "Younger Look. Better Results."
- **Sean:** SEAN P. KINCAID · 323.977.7050 · sean@stephanieyounger.com · DRE 02228607 (headshot on his MLS sheet)
- **Team:** 310.499.2020 · hello@stephanieyounger.com · stephanieyounger.com · DRE 01365696
- **Disclaimer** on every generated page: "All material is intended for informational
  purposes only and is compiled from sources deemed reliable but is subject to errors and
  omissions. This is not intended to solicit property already listed. Equal Housing Opportunity."

## Bundled assets (Sean never re-uploads these)
- `assets/` — logos, fonts, `build_proof.py` + the review set → regenerates the Proof page
- `inserts/` — evergreen branded PDFs:
  - `2026-Buyers-Guide.pdf` (process, key terms, Westside dining, Westchester living, market report)
  - `2026-School-List.pdf` (public/magnet, charter, private + neighborhood map)
  - `Lulus-Place.pdf` (Westchester community-development highlight)
  - `2026-Sellers-Guide.pdf` (for buyer-clients who also have a home to sell)

**Team-marketing selection (default every time):**
- **Always** pull only the SYG excerpt from the Buyer's Guide — the "The Stephanie Younger
  Group" intro page + the two "The Process" pages (Buyer's Guide pages 2, 4, 5). Never
  drop in the full 12-page guide; it's too long for a showing folder.
- **Schools are always generated**, never inserted. Put the property's *actual* assigned
  district and schools (with GreatSchools ratings + distances) on the generated Neighborhood
  page. The bundled `2026-School-List.pdf` is Westchester/Playa-specific — only use it when
  the property is genuinely in that footprint, otherwise it names the wrong district.
- Add `Lulus-Place.pdf` only for Westchester-area showings.
- `2026-Sellers-Guide.pdf` only when the buyer also has a home to sell.

## Step-by-step for Claude
1. Parse address(es). One = single mode; two+ = tour mode.
2. Ask Sean for the **MLS sheet PDF(s)** only. Nothing else is needed from him.
3. Auto-gather, no pauses: market stats (web search, public sources), amenities (with
   distances), property/tax/prior-listing history. Tour: route + drive times.
4. Generate branded pages — cover, market stats, neighborhood & lifestyle, property intel —
   using the brand system and `build_proof.py` as the styling reference.
5. Pick evergreen inserts by area.
6. Assemble in the build order, merge to one PDF (pypdf), and present it.

## Cover page (generated, page 1 — the folder face; make it grab attention)
Vertical stack, centered, in this order: **(1)** SYG lockup, large (~96px tall) at the top —
this is the dominant brand mark on the page. **(2)** "PRIVATE SHOWING" eyebrow, address in
Cormorant, city line. **(3)** A modest, centered property photo (~5.6in × 3.55in, not full-bleed,
thin border) sitting between the address and the "prepared for" line — it's a supporting visual,
not the dominant element. **(4)** gold hairline, "Prepared exclusively for [client]," date.
**(5)** flexible spacer. **(6)** the `syg_tagline.png` "Younger Look. Better Results." lockup,
sized to sit just above the footer — not up top, not competing with the SYG logo. **(7)** contact
footer + disclaimer pinned to the bottom.

**Hero photo sourcing (in order):** (1) an actual listing photo from the platform used for the
listing data (Redfin / Zillow / Trulia / Compass) is best — but the fetch tool can't download
image binaries and the sandbox can't reach those hosts, so if Sean can drop the saved hero
image in, use it at full res. (2) Otherwise, extract the listing photo from the MLS sheet:
rasterize at **600 dpi** (not less — lower dpi produces visible grain when printed), isolate
ONLY the interior photo (trim the green address bar, address text band, "Beds" box, map/gutter
— no MLS chrome should show), then clean it up: `cv2.fastNlMeansDenoisingColored` + a light
`bilateralFilter` pass to kill PDF-rasterization grain, a ~15% Lanczos upscale, a small
contrast/saturation/brightness lift (denoising flattens both), and finish with a gentle
`UnsharpMask` (radius ~1.6, percent ~65) — sharpen last, after denoising, or the grain comes
back. This gets meaningfully cleaner but is still a compressed embedded image, not a raw photo —
tell Sean the ceiling on quality and that a platform-sourced original will always look better.

## Guardrails
- Never fabricate market figures. Pull them live via web search each run — don't reuse
  stale numbers from a prior packet or from memory.
- Always label market stats with their source and "public estimate, not appraisal-grade."
- Never invent an MLS sheet — Sean provides them.
- Public-record data is labeled as such.
- One combined PDF, print-ready, no filler.
