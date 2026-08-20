---
name: humanize-copy
description: >
  Rewrite AI-drafted text so it reads like a person wrote it. Detects 28 machine-writing
  tells across five categories (inflation, vocabulary, structure, formatting, assistant
  artifacts), rewrites them out, puts a voice back in, then scores the result on six
  dimensions and loops until it passes.
  Triggers on: "humanize this copy", "make this sound human", "does this read like AI",
  "de-slop this text", "remove AI writing tells", "esto suena a IA", "humaniza este texto",
  "quita las muletillas de IA", "revisa que no parezca ChatGPT", "copy gate".
  Works on any text: social captions, ads, emails, blog posts, landing copy, documents.
  English-first with a Spanish section. Self-contained: no other skills required.
version: 1.0.0
author: GrowthLab (growthlab.mx)
license: MIT
---

# humanize-copy

> GrowthLab-original content. MIT licensed (see repo `LICENSE`).

> **Purpose:** Take text a model drafted and make it read like a specific person wrote it.
> That is two jobs, not one — strip the machine patterns, then put a voice back in. Do only
> the first and you get clean, dead prose, which is still obviously generated.

**Dependencies: none.** Everything this skill needs is inline. If a `product-marketing.md`
exists in the project, read it first: the voice should come from your actual brand and
audience, not from the model's idea of what sounds lively.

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

**You are here: `humanize-copy`** — it reads `product-marketing.md` for voice. Without it, Step 1 asks three questions instead.

---

## Why this works

Models write with a recognizable accent. Not because any single word gives them away, but
because the same handful of habits show up together: a preference for grand-sounding verbs, a
fondness for "not X, but Y", a compulsion to announce a point before making it, and sentences
that all come out about the same length.

Two things follow from that. First, the tells are **listable** — you can check for them
instead of squinting at the page. Second, removing them is not enough. Text with every tell
removed and no point of view is still flat, and flatness is the loudest tell there is.

So this skill does a pass for each: **subtract** the patterns, **add** a voice, then **score**
the result so you know whether it actually landed.

---

## Process

**Step 1 — Load the voice.** If `product-marketing.md` exists, pull the audience, the tone and
the words your customers actually use. If it does not, ask three questions before rewriting:
who reads this, what should they feel, and what is the one thing they should do. A rewrite
without those is a guess.

**Step 2 — Scan.** Walk the 28 tells below and flag every hit with its ID. Do not fix while you
scan; a full list first stops you from rewriting the same sentence three times.

**Step 3 — Rewrite.** Remove every flagged tell. Where a sentence exists only to set up the
next one, delete it rather than repair it.

**Step 4 — Add voice.** See "Putting a voice back in".

**Step 5 — Score and loop.** Score the draft on the six dimensions. Below 42/60, name the two
weakest dimensions, fix those specifically, and score again. Three passes maximum. If it still
fails, hand it back flagged rather than pretending it passed.

---

## The 28 tells

### A. Inflation — saying more than you know

| ID | Tell | What it looks like |
|----|------|--------------------|
| T01 | Manufactured significance | "a pivotal moment", "marks a turning point", "plays a vital role", "stands as a testament to" |
| T02 | Borrowed authority | Naming outlets, institutions or studies without citing what any of them actually said |
| T03 | Participle padding | "showcasing", "highlighting", "underscoring", "reflecting", "symbolizing" — analysis-shaped words carrying no analysis |
| T04 | Brochure adjectives | "innovative", "robust", "seamless", "cutting-edge", "vibrant", "world-class" |
| T05 | The challenges paragraph | "Despite the challenges, X continues to thrive" — a shape with no content in it |
| T06 | The bright-future close | "The future looks promising", "Exciting times ahead", "poised for growth" |
| T07 | Vague declaratives | "The stakes are high", "The implications are significant", "The reasons are structural" |

**Fix:** replace with a specific fact, a named source, or a mechanism you can explain. If you
cannot be specific, cut the sentence — a vaguer sentence in its place is not a fix.

> **The one hard rule:** never invent a number, a case study or a quote to make copy land
> better. If you do not have the figure, explain *how* the result happens instead. A reader who
> understands the mechanism trusts you more than one shown a statistic they cannot check.

### B. Vocabulary — the accent

| ID | Tell | Replace with |
|----|------|--------------|
| T08 | Model vocabulary | delve → look at · leverage/utilize → use · foster → build · enhance → improve · comprehensive → full · crucial/pivotal → important · landscape/realm → field · intricate → complex · garner → get · showcase → show · testament → proof · tapestry → (cut) |
| T09 | Avoiding "is" and "has" | serves as / stands as / functions as / represents → **is** · boasts / features / is home to → **has** |
| T10 | Adverb pile-up | really, very, truly, genuinely, literally, fundamentally, deeply, simply, actually, basically, ultimately, notably, arguably → cut. Read the sentence without it; if the meaning holds, leave it out |
| T11 | Office jargon | deep dive → close look · circle back → follow up · lean into → commit to · move the needle → change the outcome · low-hanging fruit → quick wins · best practices → what works · stakeholders → name them |
| T12 | Absolutes | every, always, never, everyone, nobody → most, rarely, or the specific case you mean |
| T13 | Compound-adjective clusters | data-driven, results-oriented, best-in-class, mission-critical, end-to-end. One or two is fine; three in a paragraph is a signature |

### C. Structure — the shapes

| ID | Tell | Fix |
|----|------|-----|
| T14 | The reversal | "It's not X. It's Y." / "The question isn't X, it's Y" → say Y. The negation of X adds nothing and the reader saw it coming |
| T15 | The runway | "Not a tool. Not a platform. A partner." → say the last one |
| T16 | Fragments for weight | "One word: trust." / "That's it. That's the strategy." → complete sentences. If the idea needs fragments to feel important, it isn't |
| T17 | Announcing instead of saying | "Here's what I mean:", "Think about it:", "What if I told you…" → make the point |
| T18 | Things doing human verbs | "the data tells us", "the market rewards", "the culture shifts" → name the person, or use "you" |
| T19 | Documentary voice | "People tend to…", "There's a tendency to…", "Nobody designed this." → put the reader in the room |
| T20 | Passive voice | "Mistakes were made", "It is believed that" → find the actor and put them first |
| T21 | Not only… but also | "It's not just X; it's Y" / "More than X, it's Y" → lead with Y |
| T22 | Forced threes | "clear, concise and compelling" — three bullets where two are honest. Two beat three, unless the three are real |
| T23 | Synonym cycling | city → metropolis → urban center across three sentences. Repeat the noun or use "it" |
| T24 | Fake ranges | "from startups to enterprises", "from planning to execution" → describe the case you actually mean |
| T25 | Metronome rhythm | Three sentences in a row within a few words of the same length; every paragraph ending on a short punchy line. Vary it on purpose |

### D. Formatting

| ID | Tell | Rule |
|----|------|------|
| T26 | Em dash habit, bold habit, emoji habit | Em dashes sparingly and never in chains. Bold one idea per section at most, and never as a "**Term:** explanation" list running down the page. No decorative emoji unless the channel genuinely calls for it. Headings in sentence case, not Title Case |

### E. Assistant artifacts

| ID | Tell | Examples |
|----|------|----------|
| T27 | Chat residue | "I hope this helps!", "Let me know if you need anything", "Great question!", "Of course!", "Feel free to…", "As of my last update", "Based on available information" |
| T28 | Throat-clearing, crutches and meta-commentary | "Here's the thing:", "Let's be honest:", "The truth is" · "Let that sink in.", "Read that again.", "Full stop." · "In this section we'll…", "As we'll see…", "Spoiler:" · stacked hedges: "it could potentially possibly be argued that it might" |

**Fix for D and E:** delete. All of it. None of it survives contact with a human editor.

---

## Beyond English

The tells above are English-shaped. Other languages have their own, and translating the list
does not catch them. Spanish, as the example this skill was built against:

| Tell | Note |
|------|------|
| Impersonal `se` | "se recomienda", "se sugiere", "se llevó a cabo" → "te recomendamos", "hicimos". This is Spanish's version of passive voice and it is the single most common structural tell |
| Filler openers | "en el mundo actual", "hoy en día", "cabe destacar que", "es importante mencionar que", "en conclusión", "sin duda alguna" → cut every one |
| Filler verbs | "potenciar", "optimizar", "maximizar", "impulsar" used as decoration → the concrete verb |
| Adjective doublets | "clara y concisa", "rápida y eficiente", "simple y sencillo" → keep one; the second never adds information |
| Title Case in headings | An English convention that does not exist in Spanish, so it reads as machine-translated |
| Adverbs | Kill the `-mente` intensifier pile (realmente, verdaderamente, sumamente). Keep short adverbs that carry meaning (`ya`, `apenas`, `casi`) — they are structural, not filler |

Working in another language: build the equivalent list before you rewrite. Ask what that
language does that English does not, and check for those.

---

## Putting a voice back in

Subtraction alone produces text that passes every check and still reads like nothing. Add:

- **A position.** React to the fact instead of reporting it neutrally.
- **Varied rhythm.** A short sentence. Then one that takes its time before it lands.
- **The second person.** "You" beats "people", "one" or "companies".
- **Trust in the reader.** Cut the justification, the softening and the explanation of the joke.
- **Specifics over categories.** The named thing beats the class it belongs to.

Voice comes from the brand and the audience, not from the model's instinct for what sounds
lively. That is what `product-marketing.md` is for.

---

## Scoring

Rate 1–10 on each. **Pass mark: 42/60.**

| Dimension | The question |
|-----------|--------------|
| Directness | Does it state things, or announce that it is about to? |
| Rhythm | Varied and natural, or metronomic? |
| Trust | Does it respect the reader, or over-explain? |
| Authenticity | Could you guess who wrote it, or could it be anyone? |
| Density | Is any sentence cuttable without loss? |
| Voice | Would a specific person write this? |

Below 42: name the two lowest dimensions, rewrite for those, re-score. Three passes maximum,
then hand it back marked `NEEDS REVIEW — 38/60, weakest: Density, Voice` rather than shipping
it as if it passed.

---

## When not to apply a rule

A rule with no off-switch will eventually ruin something good.

- **"Cut anything quotable"** is right for essays and wrong for ads. A headline is supposed to
  be memorable.
- **"Let some mess in"** is right for a blog post and wrong for a form error message, a button
  label or a legal line. Microcopy has no room for personality.
- **One honest hedge survives.** In a report or an analysis, overstating certainty to score
  higher on Directness is worse than qualifying accurately.
- **Repetition is often correct.** Repeating the right noun beats cycling synonyms (T23). Do
  not "fix" a repeat that was doing its job.

---

## Output

Return three things, in this order:

```
### Rewritten
<the text, ready to use>

### Score
Directness 8 · Rhythm 7 · Trust 8 · Authenticity 7 · Density 8 · Voice 7 — 45/60 ✅

### What changed
<two or three lines: which tells dominated the original and what you did about them>
```

---

## Worked example

**Before**

> In today's rapidly evolving digital landscape, it's crucial for businesses to leverage
> comprehensive data-driven strategies. It's not just about running ads — it's about fostering
> meaningful connections. The results speak for themselves, and the future looks bright.

Tells: T01, T04, T08 (×3), T13, T14, T26, T06, and not one checkable fact in fifty words.

**After**

> Most of the ad budgets we look at are spent before anyone checks what a lead is worth. Fix
> that first and the rest of the strategy gets easier, because you finally know which campaigns
> to kill.

Score: Directness 8 · Rhythm 7 · Trust 7 · Authenticity 8 · Density 8 · Voice 7 = **45/60**.

Shorter, makes a claim you could disagree with, and says something the reader can act on
tomorrow.

---

## References & credits

**No third-party skill, framework or copyrighted text is reproduced here.** The 28-tell
taxonomy, its groupings, the wording throughout and the examples are GrowthLab-original, MIT
licensed.

**Adapted ideas — with thanks.** The two mechanisms that give this skill its shape — pairing a
tell-by-tell rewrite with a *scored* self-audit loop, and the six dimensions used to score it —
are adapted from [`humanizalo`](https://github.com/Hainrixz/humanizalo) by Hainrixz (MIT,
Copyright © 2026 Hainrixz), which demonstrates both well and is worth installing if you want a
deeper English pattern library than the one here. MIT is compatible with this repo's licence. The
taxonomy in this skill was written from scratch rather than translated from theirs: different
categories, different IDs, different examples, and a Spanish section they do not cover. The
credit is for the ideas, which are theirs.

The underlying observation that machine-generated prose has listable, recurring habits is
widely documented across editorial style guides and community write-ups; no single source is
reproduced here.

**External tools:** none. This skill is prose and judgment — it needs no runtime, no
dependencies and no API keys.
