# es-MX locale gate

Severity levels: **CRÍTICO** and **ALTO** block delivery, **MEDIO** goes to the report, **BAJO**
is noted.

---

## Register

| Rule | Severity | Note |
|------|----------|------|
| `tú`, not `usted` | ALTO | Unless the brand's context file (`product-marketing.md`) specifies formal register. Brand guidelines win over this default. |
| Consistent register within a piece | ALTO | Switching from `tú` to `usted` mid-page is the tell that two drafts got merged. |
| Second person, not third | ALTO | See the POV check in SKILL.md Step 5. |
| Active verbs, no nominalizations | MEDIO | `tomar una decisión` → `decidir` · `hacer una revisión` → `revisar` |
| Average sentence ≤25 words | MEDIO | Rhythmic variety is expected; the average is what matters. |

---

## Spain → México substitutions

Any Spain-ism is an **ALTO** flag.

| España | México (es-MX) | Note |
|--------|----------------|------|
| vosotros / os / vuestro | ustedes / les / su | Always |
| ordenador | computadora | |
| móvil | celular / teléfono | `móvil` in a work context is a flag |
| coche | auto / carro | |
| conducir | manejar | Vehicle context |
| aparcar | estacionarse | |
| bolígrafo | pluma | |
| coger | tomar / agarrar | Never use `coger` — different connotation in MX |
| tío / tía (slang) | cuate / wey (informal) or omit | Register-dependent |
| joder | (omit) or "echar a perder" | |
| vale | ok / de acuerdo / va | |
| zumo | jugo | |
| piso (vivienda) | departamento | |
| ¿Qué tal? as a formal greeting | Hola / Buen día | |
| euros / € | pesos / $ | Specify MXN when ambiguity is possible |
| España as the reference for Spanish | México or Latinoamérica | ALTO |

---

## Conventions

| Element | es-MX standard | Wrong |
|---------|----------------|-------|
| Date | `DD/MM/AAAA` · `19 de junio de 2026` | `MM/DD/YYYY` · `junio 19, 2026` |
| Currency | `$1,500 MXN` · `$` | `€` · `1.500,00` |
| Decimal / thousands | `1,500.50` | `1.500,50` |
| Time | `9:00 a.m.` · `18:00 h` | `9 AM ET` without a MX reference |
| Phone | `81 1234 5678` · `+52 81 1234 5678` | |
| Email in formal copy | `correo` / `correo electrónico` | `email` (fine in casual social copy) |
| Percentages | `35%` | `35 por ciento` in short copy |
| Brand names | WhatsApp · Google Ads · Meta · LinkedIn | whatsapp · google ads · Facebook Ads (deprecated name) |

---

## Accents and typography

- Accents are not optional, including on capitals: `Éxito`, `Más`, `Cómo`.
- Opening question and exclamation marks are mandatory: `¿Cómo…?`, `¡Listo!`. A missing `¿` is a
  translation tell and reads as English-first drafting.
- `ñ` and `ü` intact after any copy-paste through a pipeline. A mangled `ñ` in a rendered card means
  the encoding broke, not the copy.
- One quote convention per document: `" "` or `" "`. `« »` is Spain-leaning; do not use it.
- Sentence case in every heading. Title Case does not exist in Spanish (P31).

---

## Terms that flag in client copy

| Term | Why | Instead |
|------|-----|---------|
| "soluciones integrales" | Corporate filler, says nothing | The service, named |
| "innovador" / "disruptivo" / "de vanguardia" | Unsourced superlative (P04) | What it actually does differently |
| "líderes" / "los mejores" / "únicos" | Superlative without a source — ALTO | A specific, verifiable claim |
| "sinergia" | Jargon (P12) | "trabajar juntos" |
| "potenciar" / "optimizar" as filler | AI vocabulary (P09) | The concrete verb |
| Team size, headcount, "nuestro equipo de N" | If the brand does not disclose it, it never appears | Capability, not size |
| Partner / certification claims | Only where primary evidence exists | Say only what is documented |

---

## Language-mixing

- Deliberate anglicisms that the MX market actually uses stay: `marketing`, `paid media`, `landing`,
  `ads`, `growth`, `pixel`, `remarketing`, `lead`.
- Accidental EN/ES switching mid-sentence is a **BAJO** flag, or **MEDIO** if it lands in a headline.
- Never translate a platform's UI label. If Meta's button says "Enviar mensaje", the copy says
  "Enviar mensaje".
