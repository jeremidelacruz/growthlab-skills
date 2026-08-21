# Cómo instalar / How to install

Las cinco skills de este repo son autocontenidas: un `SKILL.md` y, cuando aplica, una carpeta
`references/`. No dependen unas de otras ni de nada externo.

*All five skills in this repo are self-contained: one `SKILL.md` plus a `references/` folder
where applicable. They do not depend on each other or on anything external.*

---

## Instalación / Install

**1. Clona el repo.**

```bash
git clone https://github.com/jeremidelacruz/growthlab-skills.git
```

**2. Copia la skill que quieras.** Para un solo proyecto:

```bash
cp -r growthlab-skills/skills/design-md .claude/skills/design-md
```

Para tenerla disponible en todos tus proyectos:

```bash
cp -r growthlab-skills/skills/design-md ~/.claude/skills/design-md
```

**3. Reinicia Claude Code** para que cargue la skill.

**4. Invócala** escribiendo `/design-md`, o simplemente describe la tarea: las frases de
activación de cada skill hacen match solas.

---

## Las skills / The skills

| Skill | Qué hace |
|---|---|
| `product-marketing-md` | Convierte lo que sabes de tu producto y tu cliente en un `product-marketing.md` que cualquier LLM lee antes de escribir. |
| `design-md` | Convierte un manual de identidad (PDF, sitio vivo, imágenes) en un `design.md` verificable, más un `design-tokens.json` opcional. |
| `landing-md` | Construye una landing completa en un solo `index.html` a partir de los dos archivos de contexto. |
| `content-humanize` | Reescribe texto redactado por un modelo para que lea como si lo hubiera escrito una persona. |
| `social-calendar` | Convierte un mes, tus canales y unos temas en un paquete de contenido terminado. |

Detalle de cada una en [`../skills/README.md`](../skills/README.md).

---

## Por qué funcionan juntas / Why they work together

La mayoría de la gente usa IA para marketing pegando un prompt en un chat y esperando lo mejor.
El problema no es el prompt: es que el modelo no sabe nada de tu negocio ni de tu marca.

Estas skills existen para arreglar eso. `product-marketing.md` es la mitad de **negocio** de tu
contexto (qué vendes, a quién, por qué te compran). `design.md` es la mitad **visual** (cómo te
ves y cómo suenas). Con esos dos archivos en el proyecto, `landing-md` construye una página que
ya viene en tu marca y con tu mensaje, `content-humanize` revisa que nada suene a máquina, y
`social-calendar` planea el mes sin que tengas que recordarle a quién le hablas.

Un renglón en tu `CLAUDE.md` — *"antes de cualquier tarea creativa, lee `design.md` y síguelo"* —
es lo que convierte "hazlo on-brand" en una regla que el modelo puede verificar contra sí mismo.

---

## Contribuir / Contributing

¿Encontraste un error, o crees que algo necesita corrección de atribución? Abre un issue o
escríbenos.

---

## Contacto / Contact

- Web: [growthlab.mx](https://growthlab.mx)
- Correo: hola@growthlab.mx

---

## Licencia / License

MIT — ver [`../LICENSE`](../LICENSE).
