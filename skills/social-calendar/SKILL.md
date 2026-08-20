---
name: social-calendar
description: >
  Turn a month, a set of channels and a handful of topics into a complete social content
  package: four content pillars, a dated calendar, ready-to-publish copy for every piece
  (feed posts, carousels, short-form video scripts, stories, LinkedIn), a visual brief per
  piece, and a QA pass before anything is scheduled. Output is one markdown file.
  Triggers on: "plan my social content", "content calendar for next month", "write my
  social posts", "editorial calendar", "monthly content plan", "calendario de contenido",
  "planea mis publicaciones", "posts del mes", "contenido para redes", "guión de reel".
  Self-contained: no other skills required.
version: 1.0.0
author: GrowthLab (growthlab.mx)
license: MIT
---

# social-calendar

> GrowthLab-original content. MIT licensed (see repo `LICENSE`).

> **Purpose:** Produce a month of social content in one pass, as a single file you can hand to
> whoever schedules it. Not ideas — finished copy, with the visual each piece needs described
> well enough that a designer can build it without asking you anything.

**Dependencies: none.** Everything is inline. It reads `product-marketing.md` (audience, offer,
customer language) and `design.md` (visual rules) when they exist, and asks instead when they
do not. It also pairs with `humanize-copy` as a final gate; if that skill is installed, run it
at Step 6.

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

**You are here: `social-calendar`** — it reads both files. `product-marketing.md` decides the copy, `design.md` decides the visual briefs.

---

## Why this works

Most content calendars die for one of two reasons. Either they are a list of topics that
someone still has to write, so nothing ships. Or they are written one post at a time over three
weeks, so the voice drifts and the fourth week sounds like a different company.

This skill fixes both by doing the whole month in one sitting, with the audience and tone held
constant across every piece, and by finishing each piece — copy, hashtags, call to action,
visual brief — instead of leaving it as a prompt for later.

---

## Inputs

| Input | Required | Where it comes from |
|---|---|---|
| Month and channels | Yes | You |
| 5–10 topics, offers or key dates | Yes | You, or drawn from the pillars in Step 2 |
| Audience, offer, tone | Yes | `product-marketing.md` if it exists, otherwise Step 1 asks |
| Visual rules | No | `design.md` if it exists |
| What performed before | Recommended | Your platform analytics — it calibrates hook style and format mix |

---

## Process

### Step 1 — Load the context

Read `product-marketing.md` if it exists and pull: who the audience is, what you sell, the tone,
and the words customers actually use. If it does not exist, ask four questions and do not start
before you have answers:

1. Who reads this, specifically? (Not "small businesses" — the person, and what they are worried about.)
2. What do you sell them, and what does it cost?
3. What should this month accomplish? (Awareness, leads, launch, retention — pick one.)
4. What must never appear? (Topics, claims, competitors, anything legally restricted in your category.)

Hold these constant for the entire batch. Re-establishing context per post is what makes a
month of content sound like four different writers.

### Step 2 — Set the pillars

Four pillars, no more. Every piece belongs to exactly one, and you should be able to say which
without thinking. A default set that works for most businesses:

| Pillar | What it does | Roughly |
|---|---|---|
| **Teach** | Something useful the reader can act on today | 40% |
| **Prove** | Evidence you can do the thing: results, process, before/after | 20% |
| **Position** | What you believe that others in your category don't | 25% |
| **Human** | The people, the workspace, the mistakes, the reasons | 15% |

Adjust the mix to the month's goal — a launch month leans Prove and Position, a quiet month
leans Teach. Write the mix down; it is what stops week four from being four sales posts.

### Step 3 — Build the calendar

Pick a cadence you can sustain for six months, not one. Three good pieces a week beats seven
rushed ones, and the algorithm punishes the gap after you burn out far more than it rewards the
sprint.

For each slot decide: **date · channel · pillar · format · topic · call to action.**

Formats to rotate through so the feed does not flatten:

- **Feed post** — single image or text, one idea
- **Carousel** — one idea per slide, 5–8 slides
- **Short-form video** — 20–40 seconds, scripted
- **Story / ephemeral** — low-effort, high-frequency, good for polls and questions
- **Long-form text** — LinkedIn or a newsletter cross-post

One call to action per piece. Two is not twice the conversion, it is half.

### Step 4 — Write every piece

Draft the whole month before polishing any of it. Polish per piece and the voice drifts.

**Feed post**

```
Hook       — the first two lines, all that shows before "see more"
Body       — 3–5 concrete points, or one story with a turn in it
Close      — one call to action, phrased as a thing to do
Hashtags   — 5–10 specific ones, no generic walls
```

Hook formulas that hold up (rotate, don't repeat one twice in a month):

- **Curiosity** — "What nobody tells you about [thing]."
- **Story** — "Last week a client asked us [question]." *(only if it happened)*
- **Useful** — "How to get [result] without [the usual painful part]:"
- **Contrarian** — "We stopped doing [common practice]. Here's what changed."
- **Cost** — "This mistake costs more than people think."

**Carousel**

- Slide 1 stops the scroll: a claim, a number, or a question with a real answer coming
- Slides 2–N: one idea each, 15 words maximum on the slide, the rest in the caption
- Last slide: the call to action

**Short-form video script**

```
0–3s    Hook — spoken line, on-screen text and the visual, all three at once
3–10s   Sharpen the problem or the curiosity
10–25s  The answer, concrete and fast
25–30s  One call to action
```

Write the spoken line, the on-screen text and the shot direction as three separate columns. A
script that only has the spoken part gets improvised on camera and loses the hook.

**Story sequence**

Three to five frames: hook, content, ask. Put an interaction sticker on at least one — a poll
or a question box gives you next month's topics for free.

**Long-form text**

Open with the sharpest sentence you have, not with context. Break every two or three lines —
walls of text lose the mobile reader. Close with a question you actually want answered.

### Step 5 — Brief the visual

Every piece needs art, including the text-only ones. A text post with a quote card outperforms
a bare caption on nearly every platform, and it costs one extra step.

Write the brief so someone else can build it without asking you anything:

```
Format:      1080×1350 (feed 4:5)
Type:        quote card
On-card text: "<the strongest line from the caption, max 20 words>"
Imagery:     <photo direction, or "none — type only">
Brand notes: <colors and type from design.md, if it exists>
```

If `design.md` exists, name the exact colors and typefaces from it. If it does not, say so
plainly in the brief rather than inventing a palette.

### Step 6 — Check before you ship

Run every piece against this list. If `humanize-copy` is installed, run it here too and hold
each caption to 42/60.

- [ ] Every piece has one call to action, and it is a thing to do
- [ ] No two pieces open with the same phrase or the same hook formula
- [ ] Your brand name does not open every caption
- [ ] The pillar mix matches what you set in Step 2
- [ ] Every number, result or case is real — nothing invented to make a post land better
- [ ] Nothing from the "must never appear" list in Step 1 got in
- [ ] Hooks read well truncated: check where each platform actually cuts
- [ ] Hashtags are specific to the topic, not a generic block copied across the month
- [ ] Every piece has a visual brief, including the text-only ones
- [ ] Read three captions aloud. If you stumble, rewrite that line

---

## Output

One file: `content-calendar-YYYY-MM.md`.

```markdown
# Content calendar — March 2026

**Goal:** <the one thing this month is for>
**Pillars:** Teach 40% · Prove 20% · Position 25% · Human 15%
**Cadence:** <channels and frequency>

| # | Date | Channel | Pillar | Format | Topic | CTA |
|---|------|---------|--------|--------|-------|-----|
| 01 | Mar 3 | Instagram | Teach | Carousel | ... | Save |

---

## 01 · Mar 3 · Instagram · Teach · Carousel

**Copy**
<the finished caption, ready to paste>

**Hashtags:** #... #...

**Visual brief**
Format: 1080×1350 · Type: carousel, 6 slides
Slide 1: "<on-slide text>"
...

**Notes:** <anything the scheduler needs to know>
```

Then repeat the block for every piece. One file, everything in it, nothing left as a prompt.

---

## Two things worth getting right

**Do not invent proof.** No fabricated numbers, results, testimonials or "a client told me"
stories. If you want a piece to carry a result and you do not have one you can stand behind,
write the mechanism instead — explain *how* the result happens. It reads as more credible than
a statistic the reader cannot check, and it does not put you in the position of defending a
number you made up.

**Repetition is invisible until it isn't.** Each caption can be fine on its own while the batch
is unusable, because the same phrase opens six of them. Per-piece review will never catch that.
The bundle checks in Step 6 exist specifically for it.

---

## References & credits

**No third-party skill, framework or copyrighted text is reproduced here.** The pillar model,
the process, the hook formulas, the script structure and the output format are
GrowthLab-original, MIT licensed.

The general practices this skill organizes — content pillars, batching, hook-first writing for
mobile feeds — are common editorial knowledge documented widely across the social marketing
field. No single source is reproduced.

**Pairs with:** `product-marketing-md` and `design-md` (context files, this repo) and
`humanize-copy` (copy gate, this repo). All three are optional; this skill runs without them.

**External tools:** none. No runtime, no dependencies, no API keys.
