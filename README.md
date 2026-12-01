# GrowthLab Skills

> Skills originales de GrowthLab (Monterrey) — battle-tested en trabajo real de paid media.
> Escritos desde cero, sin dependencias, MIT. Tuyos para usar.

---

## What is this?

GrowthLab is a performance-marketing agency based in Monterrey, México. We run paid media (Google Ads, Meta) for B2C and B2B clients across Mexico, and we build our delivery on top of Claude Code.

This repository is our **public skill library** — original skills we wrote for our own workflow and cleaned up to share. They're self-contained (no dependency on other skills), MIT-licensed, and useful to anyone, not just marketers.

We studied the ecosystem — hundreds of community skills and agents — and kept what worked as *inspiration*. But everything published here is **GrowthLab-original code**: we don't re-host anyone else's skill. The external tools each skill invokes (PyMuPDF, Poppler, etc.) are credited with their licenses inside each skill.

---

## Skills

| Skill | What it does |
|---|---|
| [`product-marketing-md`](skills/product-marketing-md/SKILL.md) | Turns scattered knowledge about your product and your customer into a `product-marketing.md` context file any LLM reads before it writes ads, copy, emails, or posts. Interviews you (or auto-drafts from your site/repo), captures verbatim customer language, and enforces one rule: no invented numbers. Self-contained, no dependencies. Pairs with `design-md`. |
| [`design-md`](skills/design-md/SKILL.md) | Converts a brand identity source — PDF manuals + live sites (multi-viewport Playwright capture) + images — into a `design.md` rules file any LLM can read and verify itself against, plus an optional W3C DTCG `design-tokens.json`. Extracts exact hex values and the real embedded font names even from fully-vectorized PDFs. Self-contained, no dependencies. |
| [`gtm-md`](skills/gtm-md/SKILL.md) | Builds a `gtm.md` go-to-market file from evidence, not opinions: the buyer's trigger in their own words, an ICP defined by signals, a one-sentence positioning, **one** primary channel (the one that already converted), two price tiers, LTV:CAC built bottom-up with every guess marked, this week's message test with its kill rule written in advance, scripts, a 90-day calendar at your real cadence and an assumptions register. Self-contained, no dependencies. Reads `product-marketing.md` if it exists. |
| [`landing-md`](skills/landing-md/SKILL.md) | Builds a complete, self-contained landing page (one `index.html`) from your two context files: conversion copy with message match against your ad, your brand rules applied, hero image sourced, mobile-first build with the form in the first viewport, and a pre-launch QA gate. Self-contained, no dependencies. |
| [`content-humanize`](skills/content-humanize/SKILL.md) | Rewrites AI-drafted text so it reads like a person wrote it: 40 machine-writing tells with a full Spanish library, five format profiles (social, ads, web, email, doc), a bundle pass that catches repetition across pieces, and `check_tells.py` — a runnable script that counts the tells in your copy so the score is evidence, not vibes. Self-contained, no dependencies. |
| [`social-calendar`](skills/social-calendar/SKILL.md) | Turns two weeks, one channel and a few topics into finished content: four pillars, a dated calendar, and ready-to-publish copy for feed posts and carousels. One markdown file, nothing left as a prompt for later. A starter plan — no video, no scheduling, no analytics loop. Self-contained, no dependencies. |

### How they fit together

Three of the six write a context file. The other three read them.

```
product-marketing-md ──> product-marketing.md ─┐
                                               ├──> landing-md      (the page)
design-md ─────────────> design.md ────────────┤──> social-calendar (two weeks) 
                                               └──> content-humanize   (any draft)
gtm-md ────────────────> gtm.md               (who buys first, which channel, what you test this week)
```

`product-marketing.md` is the **business** half of your AI context: what you sell, to whom, why
they buy, and the words they use. `design.md` is the **visual** half: colors, type, logo rules,
tone. Between them they answer the questions a model would otherwise guess at.

**Nothing here calls anything else.** Each skill runs alone — when a context file is missing it
interviews you and tells you what it assumed. But write the two files once and every other skill
in the set stops asking and starts knowing. That is the whole method: context first, then the
work.

More skills coming — this repo grows as we clean up and release more of our internal toolkit.

---

## How to install a skill in Claude Code

1. Open the skill folder in [`skills/`](skills/) and copy its whole directory (the `SKILL.md` + `references/`) into your project's `.claude/skills/<skill-name>/`.
2. Restart Claude Code (or reload skills) so it picks up the new skill.
3. Invoke it by typing `/<skill-name>` in chat, or just describe the task — the skill's trigger phrases will match.

> **Tip:** `product-marketing-md` and `design-md` pair well with a `CLAUDE.md` that tells your agent *"Before any creative task, read `product-marketing.md` and `design.md` and follow them exactly."* That one line is what turns "make it on-brand" into a rule the model can actually check itself against — and "write something for my product" into copy aimed at your real customer.

---

## Why we build this way

Most teams use AI for marketing by pasting a prompt into a chatbot and hoping. We don't. The difference is **context**: our agents read a `design.md` (visual identity) and a product-marketing context file *before* they make anything. These skills are the tools that produce and enforce that context.

We're an AI-forward agency — Claude Code is part of our real delivery workflow, not a demo.

---

## 🎓 Aprende el método completo — taller presencial

Estas skills son piezas del sistema con el que operamos la agencia. El método completo lo
enseñamos en vivo en **«Haz marketing real con Claude Code»**: taller presencial en Monterrey,
laptop en mano, construyendo sobre TU negocio — tus dos archivos de contexto
(`product-marketing.md` + `design.md`), tu contenido, tus anuncios, tu landing y tu medición.
No es un curso de prompts: sales con cosas terminadas. No necesitas saber programar.

👉 **[Inscríbete aquí](https://academy.growthlab.mx/inscribirse/taller-haz-marketing-real-con-claude-code/?utm_source=github&utm_medium=readme&utm_campaign=taller-sep)**

---

## Links

- Website: [growthlab.mx](https://growthlab.mx)
- Contact: hola@growthlab.mx

---

## License

MIT — see [`LICENSE`](LICENSE). Everything here is GrowthLab-original content. The third-party *tools* a skill invokes (e.g. PyMuPDF, Poppler, fontTools) keep their own licenses, noted inside each skill's credits.
