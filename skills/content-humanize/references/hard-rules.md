# Hard rules — truth and framing

These outrank every stylistic instruction in this skill, including the ones this skill inherited
from `humanizalo`. A hit here blocks delivery no matter what the 6-dimension score says.

They exist because the upstream's core advice is *"have opinions, be specific, add a concrete
anecdote, cut anything that sounds like a press release"*. That instruction, unbraked, is a
fabrication generator: the fastest way for a model to make copy sound human is to invent a client,
a number and a Tuesday.

---

## Rule 1 · No invented figures, cases or results — **and no invented claims**

**The claims half is the one that actually catches things.** Seven independent test runs of these
skills produced zero invented figures and invented claims in every single run. The numbers rule
works. On its own it guards the wrong door.

A claim is anything a reader could check and find false, that is not a number:

| Category | Example that shipped in testing |
|---|---|
| How the service works | "the connection is read-only" — a security property, about a fintech |
| What is included | "the general service covers these nine points" |
| Operational practice | "we keep every removed part on a labeled tray" |
| Turnaround, guarantee, policy | "we reply in under five minutes" |
| What a competitor believes, charges or is bad at | "their economics depend on filling the class" |
| What the customer feels or fears | invented psychology, presented as insight |

Every one passed a numbers-only gate. Every one is a promise the business gets held to — at the
counter, in a review, or in a regulator's inbox. **A fabricated operational claim is worse than a
fabricated statistic**, because nobody asks for the source of a sentence that sounds like
housekeeping.

Same three moves as for a figure: **cite it, cut it, or mark it** `[ASSUMED — confirm before
publishing]`. Nothing unsourced and unmarked ships. When a deliverable structurally requires the
claim — an FAQ, a "how it works" section, a positioning post — that is exactly when it gets
marked, not when it gets waved through.

---

## Rule 1b · Figures

**A number ships only if the person who owns the data validated it, or it comes from a citable
public source.**

When you have neither, do not:

- round to a plausible-looking figure ("bajamos el CPL 40%")
- invent a case ("un cliente nos dijo…")
- leave a placeholder in the copy (`[dato pendiente]`, `[X%]`, `[insertar cifra]`)

Do this instead: **rewrite around the mechanism.** Explain *how* the result happens. A reader who
understands the mechanism trusts you more than a reader shown a number they cannot verify.

> **Production evidence.** A LinkedIn post drafted with a cost-per-lead-reduction figure was
> rewritten to explain the mechanism of lowering CPL without leaning on an unverified number or
> case. Score went up, not down. Same round, another post got texture from a real overheard line
> used as a direct quote instead of an invented statistic.

**Round numbers:** if the real figure is 112, write 112. "Más de 100" reads as an estimate and
loses the credibility the real number would have bought.

---

## Rule 2 · Brand non-negotiables hold

Every brand has facts it never discloses and topics it cannot touch — a team size it keeps
private, a regulated topic it is not allowed to advertise, a claim its legal team vetoed. These
live in the brand's context file (`product-marketing.md`), and a humanization pass must never
reintroduce one while "adding emotional stakes" or "being more specific".

This applies to every phrasing of the disclosure, not just the literal one: "nuestro equipo de N",
"somos N personas", "un equipo pequeño" all disclose headcount equally.

---

## Rule 3 · Filler is not an angle

A fact about the company that is irrelevant to the reader must not anchor a hook, a headline or an
aside. The most common offender is geography: a service business that works anywhere leading with
its home city is filler standing in for a differentiator.

> **Production evidence, one approval round, two posts rewritten:**
> - A post whose whole angle was "we are from [city], we work anywhere" — replaced entirely with a
>   method piece in the same calendar slot.
> - A hook built on a local joke that never connected to its own payoff — rewritten as a
>   "how to choose" piece: four questions, answered by the differentiators that already existed.
>   The visual spec was updated too, to remove every location reference.

**The nuance:** location is allowed when it is a *fact about the service* — a warehouse that only
exists in one city, a local-intent search campaign. The test: is the location a service constraint
or a genuine local signal, or is it filler standing in for a differentiator?

---

## Rule 4 · Positioning holds

Read the brand's positioning line (from `product-marketing.md`) before writing any claim of scale.

- A challenger brand does not borrow the incumbent's proof. If the brand competes on service
  quality, do not write a claim of volume because it scores higher on Directness.
- Client vetoes are absolute. A humanization pass that reintroduces a vetoed topic while "adding
  emotional stakes" is a delivery blocker.

---

## Rule 5 · Superlatives need a source

| Claim type | Action |
|------------|--------|
| Claim on the brand's approved-claims list | Ships unchanged |
| Superlative without a source ("el mejor", "líderes", "únicos") | ALTO — get a source or soften |
| Direct comparison with a named competitor | CRÍTICO — remove or redirect |
| Number or stat without a source | See Rule 1 — rewrite around the mechanism |
| Vague unquantified claim ("mejores resultados") | BAJO — offer a specific version |

**Credentials are claims too.** Partner and certification badges only appear where there is
primary evidence on file. A credential written into machine-readable markup (JSON-LD, `llms.txt`)
is a stronger claim than a logo on a page, because search engines and LLMs will repeat it.

---

## Rule 6 · First-person material must be real

If a piece needs an anecdote and you do not have one, **ask for it**. An invented "la semana pasada
un cliente me dijo…" is a fabrication wearing a friendly tone, and it is the exact failure mode the
upstream's "add a tangent, be messy, use I" advice produces.

- Personal-brand content is co-created: the angles are the author's, the craft is the model's.
- Client anecdotes come from a call, a transcript or a message — never from inference.
- When no real material exists, the piece runs on mechanism, observation or a public fact instead.
  That is a legitimate piece, not a lesser one.

---

## Rule 7 · Third-party marks are claims

If the brand's logo permissions say client logos go on the website but not inside ad creatives,
the copy respects the same line: "trabajamos con marcas como X, Y y Z" in an ad caption is the same
claim as putting their logo in the creative. Check the brand's permissions before naming anyone.

---

## Blocking behavior

If any rule above is hit:

1. Do not deliver the block, whatever it scored.
2. Report it in the bundle verdict as a hard-rule hit, named by rule number.
3. Offer the mechanism-based rewrite alongside the flag, so the fix is one decision away rather
   than a new drafting round.

```
⛔ GATE NO PASADO — 2 hits de regla dura
   R1 · Bloque 07: cifra de CPL sin validar → propuesta reescrita por mecanismo (abajo)
   R4 · Bloque 12: claim de volumen en marca retadora → sustituir por diferenciador de servicio
```
