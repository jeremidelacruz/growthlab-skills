# Format profiles

The single most common way this gate fails is running one generic pass over everything. A caption
and a 40-character headline do not obey the same rules, and the fork's advice ("let some mess in",
"add a tangent", "cut anything quotable") actively damages ad copy.

Pick the profile in Step 0. It sets the ruleset, the threshold and the character budgets.

| Profile | Threshold | Voice injection | Mess / tangents | Quotable lines | Em dash |
|---------|-----------|-----------------|-----------------|----------------|---------|
| `social` | 42/60 | Full | Allowed | Encouraged in the hook | Max 1 per paragraph |
| `ads` | 42/60 **+ budgets** | Constrained | **Off** | **Required** | **Zero** |
| `web` | 42/60 | Moderate | Off in microcopy | In the hero only | Max 1 per section |
| `email` | 42/60 | Full in body | Allowed in body | In the subject | Max 1 per email |
| `doc` | 42/60 | Professional | Off | Off | Max 1 per page |

---

## `social` — captions, carousels, Reels, Stories, LinkedIn

**Rules that dominate**

- Hook discipline: the first two lines carry the piece. Everything before "ver más" has to earn
  the tap. A throat-clearing opener (P35) in line 1 is an automatic rewrite.
- One CTA per piece. Two CTAs is a Density hit, not a bonus.
- Voice comes from the brand's context file (`product-marketing.md`). If the content calendar
  assigns the piece a pillar or intention (educate / brand / sell / community), the voice serves
  that slot, not the other way around.
- Emoji per the brand's tone: 1–2 maximum, never as bullets. Instagram does not render markdown,
  so bold and headers inside a caption are a formatting tell (P28) by definition.
- Hashtags: 5–10 targeted, grouped Nicho / Comunidad / Marca. Generic hashtag walls are inflation.

**Budgets**

| Element | Budget |
|---------|--------|
| Instagram / Facebook caption | 2,200 chars max · first ~125 visible before the cut |
| Instagram first line (hook) | ~40 chars before it wraps on mobile |
| LinkedIn post | 3,000 chars max · first ~140–210 visible before "ver más" |
| Carousel slide (on-slide text) | ≤15 words |
| Reels / TikTok hook (spoken + overlay) | 0–3 s, one sentence |
| Stories text block | ≤20 words per slide |

**What the bundle pass looks at here:** anchor phrase repeated as opener across ≥3 pieces, brand
name opening every caption, identical closing question, every piece structured hook → 3 bullets →
question.

---

## `ads` — Meta, Google RSA, display

**The gate here is the character budget, not a higher score.** Ad copy is read by a stranger in
under a second with no context, so it does need a stricter bar — but a 45 instead of a 42 was fake
precision: the six-dimension score cannot tell 44 from 46, so a three-point bump only looked
rigorous. The real gate is binary and countable: **every element inside its budget, checked, or it
does not ship.** Threshold stays 42/60 like everywhere else.

**Rules that dominate**

- **Character budget first, voice second.** A brilliant headline that truncates at 40 characters
  is a broken headline. Provide a trimmed alternative inline for anything over budget.
- Front-load. On Stories/Reels placements keep the primary under ~72 characters: everything after
  that may never be seen.
- **Zero em dashes.** They survive neither truncation nor small-screen render.
- **Mess, tangents and first-person asides are off.** So is "let some mess in" from the fork.
- **"Cut anything quotable" is off.** A headline is supposed to be memorable; that rule exists for
  essays and it does not apply here.
- Each headline must make sense standalone and in any RSA combination.
- Every claim runs the hard rules (see `hard-rules.md`) before it runs the style rules. An ad
  claim is a public, paid statement.

**Budgets — Meta**

| Element | Limit | Note |
|---------|-------|------|
| Texto principal | 125 chars visible (2,200 max) | Hook in the first 125 |
| Titular | 40 chars recommended | No truncation risk |
| Descripción | 30 chars recommended | May not show in all placements |
| Stories / Reels primary | under 72 chars | Front-load everything |
| Right column | headline only | Must be complete on its own |

**Budgets — Google RSA**

| Element | Limit | Total per RSA |
|---------|-------|---------------|
| Headline | 30 chars | 15 |
| Description | 90 chars | 4 |
| Display URL path | 15 chars each | 2 |

Required mix across the 15 headlines: 4–5 keyword-focused · 4–5 benefit-focused · 2–3 social proof ·
2–3 CTA · 1–2 differentiator. The humanization pass must not collapse that mix — if the rewrite
turns five headlines into variations of the same sentence, it failed.

---

## `web` — landing sections, FAQ, forms, microcopy

**Rules that dominate**

- **Message match.** The headline answers the ad the visitor clicked. A humanization pass that
  makes the headline wittier and breaks the match is a regression, not an improvement.
- **Microcopy is not a place for voice**:
  - Buttons carry the value, not the bare action: "Ver los precios", not "Más información".
  - Every field has a visible label, never placeholder-only. One clear noun plus helper text where
    the field can be misread: "WhatsApp (10 dígitos)".
  - Errors state cause and fix next to the field: "Ese correo no tiene @ — revísalo", never
    "Campo inválido".
  - Confirmation copy says what happens next and when: "Te escribimos por WhatsApp hoy mismo".
  - The privacy line under the form is one plain sentence, zero legalese.
- Read one section aloud as the final test. If you stumble, rewrite it.
- Hero can be quotable. A form error cannot.

**Budgets**

| Element | Budget |
|---------|--------|
| H1 / hero headline | ≤10 words |
| Subheadline | ≤20 words |
| Section heading | ≤8 words, sentence case |
| Button label | 2–4 words |
| Error message | ≤12 words |
| FAQ answer | ≤60 words |

---

## `email` — lifecycle sequences

**Rules that dominate**

- One idea per email. A nurture email that covers three things converts on none.
- Subject line: the hook rules from `social` apply, the budget rules from `ads` apply.
- No chatbot artifacts (P32) — they are most likely to survive in email, where the drafting prompt
  looked like a conversation.
- The CTA repeats at most twice and points at one destination.
- Personalization tokens read naturally when empty. `Hola {{nombre}},` that renders as `Hola ,`
  is a Density and Trust failure at the same time.

**Budgets**

| Element | Budget |
|---------|--------|
| Subject | 30–50 chars (mobile truncates near 35) |
| Preheader | 40–90 chars, must not repeat the subject |
| Body | 80–200 words for nurture, ≤120 for reactivation |
| CTA button | 2–4 words |

---

## `doc` — proposals, reports, decks, audits, briefs

**Rules that dominate**

- Professional register. "Soul" here means a document that sounds like a specific firm wrote it,
  not one that tells jokes.
- **Honest hedges stay.** A report that overstates certainty to score higher on Directness is worse
  than one that qualifies accurately. This is the one profile where a hedge can raise the score.
- Business metrics lead: revenue / CPA / ROAS / leads. Impressions and reach are supporting numbers,
  never the headline.
- Every figure carries its source or does not appear. See `hard-rules.md` rule 1.
- Feature → benefit bridge on every claim: "[feature] → lo que esto significa para ti es
  [benefit]".
- Deck copy inherits the `ads` character discipline: a slide is not a paragraph.

**Budgets**

| Element | Budget |
|---------|--------|
| Slide title | ≤8 words |
| Slide bullet | ≤12 words |
| Executive summary | ≤150 words |
| Section intro | ≤60 words |

---

## Mixed bundles

A monthly content package contains `social` copy and the `doc` copy of its own calendar. A landing
build contains `web` copy and the `ads` copy that drives to it. Run each part under its own profile
and report the scores separately. Never average across profiles: a 44 average hides an ad block
sitting at 41 under a 42 threshold, or an ad block whose headline runs 47 characters.
