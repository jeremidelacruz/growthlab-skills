---
name: landing-md
description: >
  Build a complete, self-contained landing page (one `index.html`) from your two context
  files — `product-marketing.md` (what you sell, to whom) and `design.md` (how you look).
  Triggers on: "build my landing page", "landing page from my context files",
  "hazme una landing", "construir mi landing page", "landing para mi campaña",
  "página de captación", "landing that matches my ad", "landing con mis dos archivos".
  Writes conversion copy with message match against your ad, applies your brand rules,
  sources a hero image, renders a single mobile-first HTML file, and gates everything
  through a pre-launch QA checklist. Self-contained: no other skills required.
  Reads the two context files the set is built on: `product-marketing.md` and `design.md`.
version: 0.2.0
author: GrowthLab (growthlab.mx)
license: MIT
---

# landing-md

> GrowthLab-original content. MIT licensed (see repo `LICENSE`).

> **Purpose:** Produce the page your ad clicks deserve to land on. `product-marketing.md`
> gives the words, `design.md` gives the look — this skill turns both into one
> `index.html` you can host anywhere — a marketing platform, a CMS, a static host, a plain
> server — with the
> lead form where it converts and a QA gate before any paid traffic touches it.

**Dependencies: none.** This skill does not call other skills. Everything it needs is inline.
It *pairs with* `humanize-copy` (this repo) as the copy gate — if you have it installed, run
it; if not, the embedded checklist in Step 3 covers the essentials.

---

## The set

Five skills. Two of them write a context file; the other three read it.

| Skill | What it produces | Reads |
|---|---|---|
| `product-marketing-md` | `product-marketing.md` — what you sell, to whom, why they buy | — |
| `design-md` | `design.md` — how you look and how you sound | — |
| `landing-md` | one self-contained `index.html` landing page | both files |
| `social-calendar` | a month of finished social content | both files |
| `humanize-copy` | any draft, rewritten so it reads like a person wrote it | `product-marketing.md` |

**Nothing here calls anything else.** Every skill runs alone: when a context file is missing it
asks you instead, and says what it had to assume. The files are what make the answers specific
rather than generic — write them once and every other skill in the set gets sharper.

**You are here: `landing-md`** — it consumes both files. Without them it can still build a page, but you will answer a lot of questions first.

---

## Why this works

Most landing pages fail before the visitor reads a word, for one of two reasons:

1. **The page doesn't match the ad.** Someone clicked a promise; the page greets them with a
   different one. They leave in seconds and the ad platform charges you anyway.
2. **The form is buried.** Real session recordings show scroll dying at 30–40% of page depth.
   A form parked at the bottom is invisible to most visitors even when everything else is right.

This skill builds against both failures by default: the H1 mirrors the ad, and the form lives
in the first viewport. Not as an A/B test idea — as the starting point.

### The two files this page is built from

| File | Answers | Written by |
|---|---|---|
| `product-marketing.md` | What you sell, to whom, why they buy, how they talk | `product-marketing-md` |
| `design.md` | How you look and how you sound | `design-md` |

Without them this skill still builds a page — it just has to interview you first, and the page
is only as good as the answers you improvise. With them, Step 0 is a file read and every later
step inherits decisions you already made once.

---

## Process

### Step 0 — Read the two files

Read `product-marketing.md` and `design.md` from the working folder. Extract: ICP, offer,
differentiator, customer language, tone rules, palette (exact hex), fonts, logo rules.

- Missing `product-marketing.md` → stop, run the `product-marketing-md` skill first.
- Missing `design.md` → stop, run the `design-md` skill first.
- Never invent what the files don't say. Ask the user instead.

### Step 1 — Capture the campaign inputs

Three questions before writing anything:

1. **What is the offer on THIS page?** (one offer per page — a page that sells two things sells none)
2. **Where does the traffic come from?** (Meta ad, Google ad, organic, QR at an event)
3. **What does the ad say?** Paste the actual headline/primary text. The page must repeat its
   promise — this is *message match*, and it is the single highest-leverage decision on the page.

### Step 2 — Aesthetic direction

`design.md` rules everything it specifies: exact hex values, fonts, logo usage, tone. Where it
is silent, decide with this table and stay consistent:

| Open question | Default | Because |
|---|---|---|
| Layout style | Clean, generous whitespace, one column on mobile | Dense layouts read as effort |
| Accent usage | Brand anchor color on the CTA and section accents only | One color doing one job |
| Type scale | 16px body minimum, H1 ≈ 2.25× body, `text-wrap: balance` on headings | Mobile readability |
| Contrast | Text ≥4.5:1 against its background, always | Accessibility and legibility |
| Icons | Inline SVG only, one stroke style — never emoji as icons | Emoji render differently everywhere |
| Effects | None decorative: no gradient text, no glassmorphism, no `01/02/03` eyebrows | These read as AI-generated slop |

### Step 3 — Write the copy (before any HTML)

**Above the fold:**
- **H1** — max 12 words, mirrors the ad promise. Formulas: outcome-first
  ("[Result] sin [pain]"), audience-first ("Para [ICP]: [benefit]"), problem-first
  (the question that names the pain).
- **Subheadline** — one or two sentences, adds one proof element (a number you can back, a
  timeframe, a credential). No adjectives doing the work facts should do.
- **CTA button** — `[Action verb] + [what they get]`: "Descargar la guía", "Agendar mi
  diagnóstico". Banned: "Enviar", "Registrarse", "Comenzar", "Submit".
- **The form itself renders here**, in the hero, when traffic is paid and cold. 3 fields
  maximum for a top-of-funnel offer.

**Section order (adjust to the offer, keep the logic):** proof strip → problem (in the
customer's words from `product-marketing.md`) → solution as benefits with one concrete result
each → how it works in 3 steps → testimonials with real names and numbers (only ones you can
verify — never fabricate) → FAQ answering the top objections → final CTA with risk reversal.

**Microcopy (the small text sells the click):**
- Visible label on every field, never placeholder-only; helper text where a field could be
  misread ("WhatsApp (10 dígitos)")
- Errors state the cause and the fix, next to the field ("Ese correo no tiene @ — revísalo")
- The thank-you message says what happens next and when ("Te escribimos hoy mismo")
- One plain-language privacy line under the form

**Humanization gate.** If `humanize-copy` (this repo) is installed, run the full rubric
(threshold 42/60).
If not, the minimum embedded pass: no em dashes in the copy, no "no es X, es Y" constructions,
no sentence openers like "En un mundo donde", vary sentence length, cut every adverb that
survives a second read, and read the hero out loud — if it sounds like a press release,
rewrite it.

**Language rule:** the page's copy is written in the language of the ICP as documented in
`product-marketing.md` (for GrowthLab-method users in México that's Spanish, es-MX — no
Spain-isms, no unadapted anglicisms).

### Step 4 — Hero image

- **Default: a free stock library** that permits commercial use without attribution. Search in
  English; pick an image that matches the ad creative so the visual promise carries through.
  Check the licence before you ship — "free" and "free for commercial use" are not the same thing.
- **Better than stock:** a real photo of you, your product, or your work. Real beats pretty.
- **Specs:** WebP (or AVIF), hero ≤200KB, explicit `width`/`height` attributes,
  `loading="eager"` on the hero, `loading="lazy"` on everything below the fold.
- If you hold a paid stock subscription, its assets are licensed to YOUR account — fine on your
  own pages, never redistributed as raw files or handed to a third party.

### Step 5 — Build one `index.html`

Build rules, in order of importance:

1. **Single self-contained file** — CSS inline in `<style>`, no external frameworks, no CDN
   dependencies. It must open from a double-click and survive being pasted into any host.
2. **Brand tokens once** — declare the palette from `design.md` as CSS custom properties in
   `:root`; no raw hex below that line.
3. **Mobile-first** — base styles at 375px, one breakpoint at 768px. CTA full-width on mobile,
   ≥48px tall. Form inputs `font-size: 16px` minimum (stops iOS zoom). No horizontal scroll.
4. **Form in the first viewport** (paid cold traffic default) with hidden UTM fields
   (`utm_source/medium/campaign/content/term`) populated by a small JS snippet from the URL —
   plus `fbclid`/`gclid` capture if present.
5. **Performance** — target LCP under 2.5s: one optimized image above the fold,
   `font-display: swap`, reserve space for anything that loads late (CLS <0.1).
6. **A thank-you state** — either a `gracias.html` or an inline confirmation block, saying
   what happens next. The conversion event fires here.

### Step 6 — QA gate (do not send traffic without it)

- [ ] H1 repeats the ad's promise (read them side by side)
- [ ] Offer visible without scrolling, on a 375px screen
- [ ] ONE call to action (repeated is fine; competing is not)
- [ ] Form ≤3 fields, visible labels, keyboard types match inputs (email/tel)
- [ ] Nothing in the copy disqualifies the exact ICP the campaign targets (minimums,
      prerequisites, "solo para X") — check against `product-marketing.md`
- [ ] Text contrast ≥4.5:1; tap targets ≥48px; no horizontal scroll
- [ ] Hero image ≤200KB; page total under 2MB
- [ ] UTM fields present and populated (test with `?utm_source=test` in the URL)
- [ ] Thank-you state exists and the conversion tag fires on it (GTM/pixel — verify with a
      test submission BEFORE spending a peso)
- [ ] Every number on the page is one you can defend. No invented stats, ever.

### Step 7 — Publish and wire

Host the file anywhere that serves static HTML. Then wire the
conversion: one well-built form-submit trigger in Google Tag Manager can feed Meta and Google
at the same time — set it up once, verify it in both platforms, and only then activate spend.

---

## Output

- `index.html` — the complete landing page, self-contained
- `gracias.html` (or inline thank-you state) — with the conversion event
- A filled QA gate (Step 6) — the page ships only when every box is checked

---

## Credits and inspiration

GrowthLab-original text. While writing our internal landing tooling we studied and admired
(without re-hosting): **UI/UX Pro Max** by Next Level Builder (MIT) for its style/palette/
typography decision databases, **impeccable** (Apache 2.0) for its anti-slop HTML production
standards, and **huashu-design** by alchaincyf (MIT) for its self-contained HTML craft.
The copy gate pairs with **`humanize-copy`** (this repo), whose scored audit loop is itself
adapted from **humanizalo** by Hainrixz (github.com/Hainrixz/humanizalo, MIT).
