---
name: humanize-copy
description: >
  Rewrite AI-drafted text so it reads like a person wrote it. Detects the 16 most common machine-writing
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

**No skill dependencies.** This skill never calls another skill. It *reads* one optional context
file, `product-marketing.md`, for voice, and works without it — see Step 1.

---

## The set

This skill is one of five in the same repo. Two of them write a context file; three read it.

`product-marketing-md` writes `product-marketing.md` (what you sell, to whom, why they buy).
`design-md` writes `design.md` (how you look and how you sound). Those two files are read by
`landing-md`, `social-calendar` and `humanize-copy`.

**You need none of them to run this one.** They are separate downloads from
[github.com/jeremidelacruz/growthlab-skills](https://github.com/jeremidelacruz/growthlab-skills),
and if this file is all you have, everything below still works.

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

## The source rule

Everything you write about the business, its customers or its competitors has to trace back to
something you were given. **Not just numbers. Claims too.**

A claim is anything a reader could check and find false:

- how the service works, or what is included in it
- a security, safety or privacy property ("the connection is read-only")
- a turnaround time, a guarantee, a policy
- what a competitor believes, charges or is bad at
- what the customer feels, fears or wants

Three moves, in this order:

1. **Cite it.** It came from a context file or the person told you. Use it.
2. **Cut it.** No source? Delete the sentence. Replacing it with a vaguer sentence is not a fix.
3. **Mark it.** If the piece structurally needs something you were not given, write it and mark
   that line `[ASSUMED — confirm before publishing]`.

**Nothing unsourced and unmarked ships.** A marked guess is a question for the owner. An unmarked
guess is a promise they get held to.

> This rule is wider than it used to be for a reason. In testing, a run of this skill published
> "the connection is read-only" about a fintech product, and another asserted that a mechanic
> keeps every removed part on a labeled tray. Neither is a number, so a numbers-only rule waved
> both through. Both are promises somebody would have been held to.

### When you cannot ask

If you are running unattended, or inside someone else's workflow, and the questions below cannot
be answered: **do not stop, and do not assume silently.** State the questions, answer each with
the most defensible assumption you can support, mark them, and put them in an `## Assumptions`
block at the top of what you deliver. The reader needs to see the guesses before they see the work.

---

## Process

**Step 1 — Load the voice.** If `product-marketing.md` exists, pull the audience, the tone and
the words your customers actually use. If it does not, ask three questions before rewriting:
who reads this, what should they feel, and what is the one thing they should do. A rewrite
without those is a guess.

**Step 2 — Scan.** Walk the 16 tells below and flag every hit with its ID. Do not fix while you
scan; a full list first stops you from rewriting the same sentence three times.

**Step 3 — Rewrite.** Remove every flagged tell. Where a sentence exists only to set up the
next one, delete it rather than repair it.

**Step 4 — Add voice.** See "Putting a voice back in".

**Step 5 — Score and loop.** Score the draft on the six dimensions. Below 42/60, name the two
weakest dimensions, fix those specifically, and score again. Three passes maximum. If it still
fails, hand it back flagged rather than pretending it passed.

---

## The 16 tells

The ones that show up most. They are not the whole list — see "What this skill does not do".

### A. Inflation — saying more than you know

| ID | Tell | What it looks like |
|----|------|--------------------|
| T01 | Manufactured significance | "a pivotal moment", "marks a turning point", "plays a vital role", "stands as a testament to" |
| T02 | Brochure adjectives | "innovative", "robust", "seamless", "cutting-edge", "vibrant", "world-class" |
| T03 | Vague declaratives and formula closings | "The stakes are high", "The implications are significant" · "The future looks promising", "Exciting times ahead" |

**Fix:** replace with a specific fact, a named source, or a mechanism you can explain. If you
cannot be specific, cut the sentence — a vaguer sentence in its place is not a fix.

### B. Vocabulary — the accent

| ID | Tell | Replace with |
|----|------|--------------|
| T04 | Model vocabulary | delve → look at · leverage/utilize → use · foster → build · enhance → improve · comprehensive → full · crucial/pivotal → important · landscape/realm → field · intricate → complex · showcase → show · testament → proof |
| T05 | Avoiding "is" and "has" | serves as / stands as / functions as / represents → **is** · boasts / features / is home to → **has** |
| T06 | Adverb pile-up | really, very, truly, genuinely, literally, fundamentally, deeply, simply, actually, basically, ultimately, notably → cut. Read the sentence without it; if the meaning holds, leave it out |
| T07 | Office jargon | deep dive → close look · circle back → follow up · lean into → commit to · move the needle → change the outcome · best practices → what works · stakeholders → name them |

### C. Structure — the shapes

| ID | Tell | Fix |
|----|------|-----|
| T08 | The reversal | "It's not X. It's Y." / "The question isn't X, it's Y" → say Y. The negation of X adds nothing and the reader saw it coming |
| T09 | Announcing instead of saying | "Here's what I mean:", "Think about it:", "What if I told you…" → make the point |
| T10 | Things doing human verbs | "the data tells us", "the market rewards", "the culture shifts" → name the person, or use "you" |
| T11 | Passive voice | "Mistakes were made", "It is believed that" → find the actor and put them first |
| T12 | Metronome rhythm | Three sentences in a row within a few words of the same length; every paragraph ending on a short punchy line. Vary it on purpose |

### D. Formatting

| ID | Tell | Rule |
|----|------|------|
| T13 | Em dash, bold, emoji and Title Case habits | Em dashes sparingly, never in chains. Bold one idea per section at most, and never as a "**Term:** explanation" list running down the page. No decorative emoji unless the channel calls for it. Headings in sentence case |

### E. Assistant artifacts

| ID | Tell | Examples |
|----|------|----------|
| T14 | Chat residue | "I hope this helps!", "Let me know if you need anything", "Great question!", "Feel free to…", "As of my last update" |
| T15 | Throat-clearing and emphasis crutches | "Here's the thing:", "Let's be honest:", "The truth is" · "Let that sink in.", "Read that again.", "Full stop." |
| T16 | Stacked hedges | "it could potentially possibly be argued that it might" → pick a position, or use one honest qualifier |

**Fix for D and E:** delete. All of it. None of it survives contact with a human editor.

---

## Beyond English

The tells above are English-shaped, and translating the list does not catch what another
language does on its own. Spanish, as the example this skill was built against:

| Tell | Note |
|------|------|
| Impersonal `se` | "se recomienda", "se sugiere", "se llevó a cabo" → "te recomendamos", "hicimos". Spanish's version of passive voice, and the most common structural tell |
| Filler openers | "en el mundo actual", "hoy en día", "cabe destacar que", "en conclusión", "sin duda alguna" → cut every one |
| Adjective doublets | "clara y concisa", "rápida y eficiente", "simple y sencillo" → keep one; the second never adds information |
| Title Case in headings | An English convention that does not exist in Spanish, so it reads as machine-translated |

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

Rate 1–10 on each. **Pass mark: 42/60.** Write a half-sentence of justification next to each
number — a score you cannot justify is a number you picked, not a reading.

| Dimension | 1–3 | 4–6 | 7–10 |
|---|---|---|---|
| **Directness** | Most claims arrive wrapped in a setup or a hedge | Mostly direct, occasional hedge | Claims land first, unhedged |
| **Rhythm** | Three or more consecutive sentences within ~3 words of the same length | Some variation | Lengths visibly differ; at least one deliberate short sentence |
| **Trust** | Superlatives or claims with no source | Measured, sourced where it matters | A specific fact, or a mechanism explained |
| **Authenticity** | Swap the brand name and nothing changes | Recognizably the category | Recognizably this business |
| **Density** | A sentence could be cut with no loss | Nothing obviously padded | Every sentence advances the idea |
| **Voice** | No position taken | Mild personality | Someone with an opinion wrote this |

**The honest limit.** This is a structured judgment, not a measurement. It reliably separates a
30 from a 50 and tells you nothing useful between 44 and 46. Treat 42 as the line under which you
should not hand the text over — not as a certification you can wave at someone.

Below the line: name the two lowest dimensions, rewrite for those specifically, re-score. Three
passes maximum, then hand it back marked `NEEDS REVIEW — 38/60, weakest: Density, Voice` rather
than shipping it as if it passed.

---

## When not to apply a rule

A rule with no off-switch will eventually ruin something good.

- **"Cut anything quotable"** is right for essays and wrong for ads. A headline is supposed to
  be memorable.
- **"Let some mess in"** is right for a blog post and wrong for a form error message, a button
  label or a legal line. Microcopy has no room for personality.
- **One honest hedge survives.** In a report or an analysis, overstating certainty to score
  higher on Directness is worse than qualifying accurately.
- **Repetition is often correct.** Repeating the right noun beats reaching for a synonym. Do
  not "fix" a repeat that was doing its job.

---

## Output

Return these, in this order. If you had to assume anything (Step 1 with no context file, an
unknown format or channel), the assumptions block comes first — the reader needs the guesses
before the work.

```
### Assumptions
<only if you had to make any; one line each, or omit the block entirely>

### Rewritten
<the text, ready to use>

### Score
Directness 8 · Rhythm 7 · Trust 8 · Authenticity 7 · Density 8 · Voice 7 — 45/60 PASS
<half a sentence per dimension, justifying it>

### What changed
<name the tells that dominated the original and what you did about each; as long as it takes>
```

Use `PASS` or `NEEDS REVIEW` as words. No check marks: T13 forbids decorative emoji, and a
skill that breaks its own rule in its own output template has no standing to enforce it.

---

## Worked example

**Before**

> In today's rapidly evolving digital landscape, it's crucial for businesses to leverage
> comprehensive data-driven strategies. It's not just about running ads — it's about fostering
> meaningful connections. The results speak for themselves, and the future looks bright.

Tells: T01, T03, T04 (×3), T08, T13, and not one checkable fact in fifty words.

**After**

> Most of the ad budgets we look at are spent before anyone checks what a lead is worth. Fix
> that first and the rest of the strategy gets easier, because you finally know which campaigns
> to kill.

Score: Directness 8 · Rhythm 7 · Trust 7 · Authenticity 8 · Density 8 · Voice 7 = **45/60**.

Shorter, makes a claim you could disagree with, and says something the reader can act on
tomorrow.

---

## What this skill does not do

It cleans **one text at a time**, against the sixteen most common tells. Deliberately, it stops
there:

- **It is not the whole list.** The tells here are the frequent ones. Others — borrowed
  authority, forced threes, synonym cycling, fake ranges, negative listing, meta-commentary —
  are real and this skill will walk past them.
- **It does not check a batch.** Ten captions can each pass on their own while the set is
  unusable, because six of them open the same way. Reviewing one piece at a time cannot see it.
- **It has no format awareness.** A 40-character ad headline and a blog paragraph get the same
  advice here, and they should not: "vary your rhythm, let some mess in" ruins a headline.
- **It has no locale rules.** It will not catch a Spain-ism in Mexican copy, a currency symbol
  from the wrong market, or a date in the wrong format.
- **It does not verify truth.** It flags a hyped claim as hype; it cannot tell you whether the
  number in your draft is real.
- **It does not measure.** The score is a judgment call, self-reported. Nothing counts anything.

A score is not proof. If you need copy that holds up across a whole campaign — every piece, in
one voice, in one market, with every claim standing — that is a different kind of work than
fixing a paragraph.

---

## References & credits

**No third-party skill, framework or copyrighted text is reproduced here.** The 16-tell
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
