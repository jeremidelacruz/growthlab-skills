#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
content-humanize — deterministic AI-tell pre-check.

Counts the tells that are countable so the 6-dimension score is anchored on evidence instead of
self-report. It does NOT produce the score: that is judgment. It produces the evidence file.

Usage
-----
    python check_tells.py <file-or-dir> [more paths...] [options]
    cat draft.md | python check_tells.py -

Options
-------
    --profile {social,ads,web,email,doc}   ruleset + character budgets (default: social)
    --lang    {es,en,auto}                 phrase lists to apply (default: auto)
    --brand   "Nombre"                     brand name, for the bundle "brand opens every block" check
    --json                                 machine-readable output
    --quiet                                totals only

Exit codes
----------
    0  no hits
    1  hits found (use it as a gate in a script)
    2  bad invocation

Stdlib only. No dependencies.
"""

import argparse
import glob
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict

# --------------------------------------------------------------------------------------
# Phrase libraries. Pattern IDs match references/patterns-es-mx.md and patterns-en.md.
# --------------------------------------------------------------------------------------

ES_PHRASES = {
    "P01": ["momento clave", "un antes y un después", "juega un papel fundamental",
            "juega un rol fundamental", "representa un hito", "es un testimonio de",
            "no es casualidad que", "marca un antes"],
    "P03": ["simbolizando", "reflejando", "demostrando así", "consolidando",
            "posicionando a", "permitiendo así", "logrando con ello"],
    "P04": ["innovador", "innovadora", "disruptivo", "disruptiva", "de vanguardia",
            "revolucionario", "robusto", "robusta", "solución integral",
            "soluciones integrales", "de primer nivel", "líder del mercado",
            "líderes del mercado", "clase mundial"],
    "P05": ["los expertos coinciden", "estudios demuestran", "según reportes de la industria",
            "se sabe que", "muchos afirman", "diversos estudios"],
    "P06": ["a pesar de los desafíos", "a pesar de los retos"],
    "P07": ["el futuro es prometedor", "sin duda seguirá creciendo",
            "las oportunidades son enormes", "solo queda esperar"],
    "P08": ["las implicaciones son enormes", "lo que está en juego", "el impacto es innegable",
            "las razones son estructurales"],
    "P09": ["potenciar", "optimizar", "maximizar", "impulsar", "profundizar en",
            "adentrarnos", "panorama actual", "ecosistema digital", "sinergia", "sinergias",
            "holístico", "holística", "apalancar", "en aras de", "valor agregado",
            "aprovechar al máximo", "experiencia sin fricciones"],
    "P10": ["funge como", "se erige como", "se posiciona como", "se consolida como",
            "constituye un", "representa un", "cuenta con", "dispone de", "ostenta"],
    "P11": ["realmente", "verdaderamente", "sumamente", "extremadamente", "altamente",
            "ampliamente", "notablemente", "significativamente", "considerablemente",
            "básicamente", "esencialmente", "literalmente", "simplemente", "prácticamente",
            "definitivamente", "indudablemente", "absolutamente", "totalmente",
            "completamente", "increíblemente"],
    "P12": ["llevar al siguiente nivel", "romper paradigmas", "generar valor", "agregar valor",
            "mover la aguja", "poner sobre la mesa", "cerrar el círculo",
            "en la misma página", "hacer sinergia", "tomar acción", "ganar-ganar",
            "a nivel de", "en términos de", "mejores prácticas", "stakeholders"],
    "P14": ["clara y concisa", "claro y conciso", "rápida y eficiente", "rápido y eficiente",
            "simple y sencillo", "ágil y flexible", "fácil y rápido", "seguro y confiable",
            "práctico y funcional", "orientado a resultados", "basado en datos",
            "de punta a punta", "en tiempo real", "de alto impacto", "hecho a la medida",
            "360 grados"],
    "P15": ["no se trata de", "la pregunta no es", "deja de ser", "no porque", "no es solo"],
    "P18": ["¿y si te dijera", "¿sabías que", "¿alguna vez te ha pasado", "piénsalo un momento",
            "déjame explicarte", "te lo pongo así"],
    "P19": ["los datos nos dicen", "el mercado premia", "la industria evoluciona",
            "la tecnología permite", "el algoritmo decide", "la estrategia se construye",
            "la cultura cambia"],
    "P20": ["la gente tiende a", "es común que las empresas", "existe la tendencia a",
            "históricamente, las empresas", "nadie lo diseñó"],
    "P21": ["se recomienda", "se sugiere", "se debe considerar", "se llevó a cabo",
            "se realizó", "se implementaron", "se puede observar", "se espera que",
            "fue aprobado por", "fue creado por"],
    "P22": ["no solo", "no sólo", "más allá de", "no únicamente"],
    "P25": ["desde startups hasta", "desde la planeación hasta", "desde lo estratégico hasta"],
    "P26": ["ahora bien", "dicho esto", "en este sentido"],
    "P32": ["¡claro!", "¡por supuesto!", "¡excelente pregunta", "espero que esto te ayude",
            "avísame si necesitas", "con gusto te ayudo", "estoy aquí para ayudarte",
            "me alegra que preguntes"],
    "P33": ["hasta mi última actualización", "según la información disponible",
            "al momento de escribir", "no tengo acceso a datos"],
    "P34": ["excelente punto", "muy buena observación", "gran pregunta"],
    "P35": ["aquí va la cosa", "la verdad incómoda", "seamos honestos", "te voy a ser sincero",
            "vamos a hablar de", "hablemos de", "la realidad es que", "lo que pocos te dicen",
            "déjame contarte"],
    "P36": ["así de simple", "que eso cale", "léelo otra vez", "y esto importa porque",
            "no te confundas", "ojo con esto", "y no es exageración"],
    "P37": ["en este artículo veremos", "como veremos más adelante", "te explico paso a paso",
            "antes de entrar en materia", "spoiler:", "pista:", "eso es tema de otro"],
    "P38": ["te lo prometo", "genuinamente difícil", "esto sí importa", "y esto es lo interesante"],
    "P39": ["con el fin de", "debido al hecho de que", "en la actualidad",
            "tiene la capacidad de", "es importante mencionar", "es importante destacar",
            "cabe destacar", "cabe mencionar", "vale la pena señalar", "hoy en día",
            "en el mundo actual", "en la era digital", "en el dinámico mundo",
            "a la hora de", "en lo que respecta a", "por otro lado", "de alguna manera",
            "en cierto sentido", "el hecho de que", "en base a", "en última instancia",
            "en conclusión", "sin duda alguna", "en resumen", "en primer lugar"],
    "P40": ["podría llegar a ser", "quizá tal vez", "es posible que en algunos casos",
            "en cierta medida podría", "podría potencialmente"],
}

EN_PHRASES = {
    "P01": ["pivotal moment", "serves as testament", "vital role", "significant milestone"],
    "P03": ["symbolizing", "reflecting the", "showcasing", "highlighting the", "underscoring"],
    "P04": ["nestled", "breathtaking", "vibrant", "stunning", "renowned", "groundbreaking"],
    "P05": ["experts believe", "industry reports suggest", "observers note", "studies show"],
    "P06": ["despite challenges", "despite the challenges"],
    "P07": ["the future looks bright", "exciting times ahead", "poised for growth"],
    "P08": ["the stakes are high", "the implications are significant",
            "the reasons are structural"],
    "P09": ["additionally", "furthermore", "moreover", "delve into", "crucial", "pivotal",
            "paramount", "comprehensive", "seamless", "robust", "leverage", "utilize",
            "harness", "foster", "garner", "impactful", "intricate", "nuanced",
            "multifaceted", "tapestry", "testament", "transformative", "landscape",
            "realm", "elevate", "encompass", "meticulous", "spearhead", "showcase"],
    "P10": ["serves as", "stands as", "functions as", "acts as", "constitutes", "boasts",
            "is home to", "possesses"],
    "P11": ["really", "very", "literally", "genuinely", "truly", "fundamentally",
            "inherently", "deeply", "incredibly", "remarkably", "absolutely", "definitely",
            "certainly", "undoubtedly", "profoundly", "just ", "actually", "honestly",
            "simply", "basically", "essentially", "virtually", "practically", "ultimately",
            "notably", "arguably", "increasingly"],
    "P12": ["navigate the", "unpack", "lean into", "game-changer", "double down", "deep dive",
            "moving forward", "circle back", "at the end of the day", "bandwidth", "synergy",
            "paradigm shift", "low-hanging fruit", "north star", "stakeholders",
            "best practices", "value proposition", "thought leader", "ecosystem"],
    "P14": ["cross-functional", "data-driven", "client-facing", "decision-making",
            "well-known", "high-quality", "real-time", "long-term", "end-to-end",
            "results-oriented", "best-in-class", "mission-critical", "industry-leading"],
    "P15": ["it's not just", "isn't the problem", "the answer isn't", "the question isn't",
            "stops being"],
    "P18": ["what if", "here's what i mean", "think about it:", "consider this:",
            "let me explain", "bear with me"],
    "P19": ["the data tells us", "the market rewards", "the industry evolves",
            "technology enables", "the culture shifts", "the research indicates"],
    "P20": ["nobody designed this", "people tend to", "one might argue",
            "it's not uncommon to", "there's a tendency to"],
    "P21": ["was created", "it is believed that", "mistakes were made", "has been shown that",
            "steps were taken", "was completed"],
    "P22": ["not only", "not merely", "more than just", "beyond that"],
    "P25": ["from startups to", "from planning to execution", "from individuals to"],
    "P26": ["look,", "so, ", "now, "],
    "P32": ["i hope this helps", "let me know if you need", "great question",
            "i'd be happy to help", "feel free to", "don't hesitate to"],
    "P33": ["as of my last update", "based on available information", "at the time of writing",
            "i don't have access to real-time"],
    "P34": ["you raise an excellent point", "that's a brilliant observation"],
    "P35": ["here's the thing", "the uncomfortable truth", "let me be clear", "the truth is",
            "let's talk about", "we need to talk about"],
    "P36": ["full stop.", "let that sink in", "read that again", "make no mistake",
            "here's why that matters"],
    "P37": ["in this section", "as we'll see", "let me walk you through", "spoiler:", "hint:",
            "but that's another post"],
    "P38": ["i promise", "this is genuinely hard", "actually matters", "the quiet power of"],
    "P39": ["in order to", "due to the fact that", "at this point in time",
            "has the ability to", "it is important to note", "it's worth noting",
            "in a world where", "when it comes to", "it should be noted that",
            "for all intents and purposes", "in the event that", "in light of"],
    "P40": ["could potentially", "it could be argued that it might", "perhaps some evidence"],
}

SPAIN_ISMS = ["vosotros", "vuestro", "vuestra", "ordenador", "coger", "aparcar", "bolígrafo",
              "zumo", "conducir el", "gilipollas", "hostia", "chaval", "móvil", "coche",
              "piso de", "vale, ", "¿qué tal?"]

HEDGE_WORDS = ["quizá", "quizás", "tal vez", "posiblemente", "podría", "puede que",
               "en cierta medida", "de algún modo", "maybe", "perhaps", "possibly",
               "might", "could", "somewhat"]

EMOJI_RE = re.compile(
    "[" "\U0001F300-\U0001F5FF" "\U0001F600-\U0001F64F" "\U0001F680-\U0001F6FF"
    "\U0001F900-\U0001F9FF" "\U00002600-\U000026FF" "\U00002700-\U000027BF"
    "\U0001FA70-\U0001FAFF" "\U00002190-\U000021FF" "\U00002B00-\U00002BFF" "]"
)

# label -> (max chars, profiles where it applies)
BUDGETS = {
    "titular": 40, "headline": 40, "título": 40,
    "texto principal": 125, "primary": 125, "primary text": 125,
    "descripción": 30, "description": 30,
    "asunto": 50, "subject": 50,
    "preheader": 90, "preencabezado": 90,
    "cta": 24, "botón": 24, "button": 24,
    "h1": 70, "hero": 70,
}
GOOGLE_BUDGETS = {"headline": 30, "titular": 30, "descripción": 90, "description": 90}

PROFILE_RULES = {
    #                emdash/para  bold/1k  emoji/block  mente/100w
    "social": {"emdash": 1, "bold": 6, "emoji": 4, "mente": 2.0},
    "ads":    {"emdash": 0, "bold": 0, "emoji": 2, "mente": 0.5},
    "web":    {"emdash": 1, "bold": 4, "emoji": 0, "mente": 1.0},
    "email":  {"emdash": 1, "bold": 4, "emoji": 2, "mente": 1.5},
    "doc":    {"emdash": 1, "bold": 8, "emoji": 0, "mente": 1.5},
}

SENT_SPLIT = re.compile(r"(?<=[.!?…])\s+")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
BLOCK_SPLIT = re.compile(r"^#{2,4}\s+", re.MULTILINE)


# --------------------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------------------

def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


def detect_lang(text):
    es_markers = (" el ", " la ", " que ", " para ", " con ", " los ", " una ", "ñ", "¿", "á", "é")
    hits = sum(text.lower().count(m) for m in es_markers)
    return "es" if hits >= 5 else "en"


def read_paths(paths):
    """Return [(name, text)]. Directories expand to *.md and *.txt. '-' reads stdin."""
    out = []
    for p in paths:
        if p == "-":
            out.append(("<stdin>", sys.stdin.read()))
            continue
        if os.path.isdir(p):
            files = sorted(glob.glob(os.path.join(p, "**", "*.md"), recursive=True) +
                           glob.glob(os.path.join(p, "**", "*.txt"), recursive=True))
        else:
            files = sorted(glob.glob(p)) or [p]
        for f in files:
            try:
                with open(f, "r", encoding="utf-8", errors="replace") as fh:
                    out.append((f, fh.read()))
            except OSError as e:
                print("  no se pudo leer %s: %s" % (f, e), file=sys.stderr)
    return out


def sentences(text):
    plain = re.sub(r"[`*_>#\[\]()]", " ", text)
    plain = re.sub(r"https?://\S+", " ", plain)
    return [s.strip() for s in SENT_SPLIT.split(plain) if len(s.strip().split()) >= 3]


def blocks_of(name, text):
    """Split a file into pieces on H2-H4 headings. Falls back to the whole file."""
    parts = BLOCK_SPLIT.split(text)
    if len(parts) <= 1:
        return [(name, text)]
    heads = re.findall(r"^#{2,4}\s+(.*)$", text, re.MULTILINE)
    out = []
    for i, body in enumerate(parts[1:]):
        title = heads[i].strip() if i < len(heads) else "bloque %d" % (i + 1)
        # BLOCK_SPLIT eats the "### " marker but leaves the title text. Put the marker back so
        # the heading checks still see a heading and the bundle checks still skip it as a line.
        out.append(("%s :: %s" % (os.path.basename(name), title[:48]), "### " + body))
    return out


def line_of(text, index):
    return text.count("\n", 0, index) + 1


# --------------------------------------------------------------------------------------
# Per-file checks
# --------------------------------------------------------------------------------------

def check_phrases(text, lang):
    hits = []
    lower = text.lower()
    lib = ES_PHRASES if lang == "es" else EN_PHRASES
    for pid, phrases in lib.items():
        for ph in phrases:
            start = 0
            while True:
                i = lower.find(ph, start)
                if i == -1:
                    break
                hits.append((pid, ph, line_of(text, i)))
                start = i + len(ph)
    return hits


def check_spain_isms(text):
    hits = []
    lower = text.lower()
    for w in SPAIN_ISMS:
        i = lower.find(w)
        if i != -1:
            hits.append(("LOCALE", w, line_of(text, i)))
    return hits


def check_emdash(text, limit):
    """Only prose counts. Table rows, list items and headings use the raya as a separator,
    which is document formatting, not the P27 tell."""
    hits = []
    for pnum, para in enumerate(text.split("\n\n")):
        prose = "\n".join(l for l in para.split("\n")
                          if not l.strip().startswith(("|", "-", "*", "#", ">")))
        n = prose.count("—")
        if n > limit:
            hits.append(("P27", "%d rayas en un párrafo (máx %d)" % (n, limit), pnum + 1))
    return hits


def check_mente(text, limit_per_100w):
    words = len(text.split()) or 1
    n = len(re.findall(r"\b\w+mente\b", text, re.IGNORECASE))
    rate = n * 100.0 / words
    if rate > limit_per_100w:
        return [("P11", "%d adverbios -mente (%.1f/100 palabras, máx %.1f)"
                 % (n, rate, limit_per_100w), 0)], n
    return [], n


def check_rhythm(text):
    """Three consecutive sentences within +/-3 words of each other."""
    hits = []
    lens = [len(s.split()) for s in sentences(text)]
    for i in range(len(lens) - 2):
        a, b, c = lens[i:i + 3]
        if max(a, b, c) - min(a, b, c) <= 3:
            hits.append(("P26", "3 oraciones seguidas de largo casi igual (%d/%d/%d palabras)"
                         % (a, b, c), 0))
    return hits


def check_triads(text):
    """Forced rule of three: three coordinated items of the same shape."""
    pat = re.compile(r"\b(\w{4,}),\s+(\w{4,})\s+y\s+(\w{4,})\b", re.IGNORECASE)
    return [("P23", "triada '%s, %s y %s'" % m.groups(), line_of(text, m.start()))
            for m in pat.finditer(text)]


def check_bold(text, limit_per_1k, profile="social"):
    scan = text
    if profile in ("ads", "email", "web"):
        # Copy bundles label their fields ("**Titular:** ..."). That is document structure,
        # not the P28 inline-header tell, so it does not count against the copy.
        scan = re.sub(r"^\s*\*\*[^*\n]+:\*\*", "", scan, flags=re.MULTILINE)
    n = len(re.findall(r"\*\*[^*\n]+\*\*", scan))
    chars = max(len(text), 1)
    rate = n * 1000.0 / chars
    if rate > limit_per_1k:
        return [("P28", "%d negritas (%.1f/1000 caracteres, máx %.1f)"
                 % (n, rate, limit_per_1k), 0)], n
    return [], n


def check_emoji(text, limit):
    n = len(EMOJI_RE.findall(text))
    if n > limit:
        return [("P29", "%d emojis (máx %d para este perfil)" % (n, limit), 0)], n
    return [], n


def check_title_case(text, lang):
    if lang != "es":
        return []
    hits = []
    for i, line in enumerate(text.split("\n"), 1):
        m = HEADING_RE.match(line)
        if not m:
            continue
        head = m.group(2).strip()
        # Internal slugs and section markers are not prose headings: skip anything with a
        # separator, a digit, or written in full caps.
        if any(ch in head for ch in "·|—:/()[]") or re.search(r"\d", head):
            continue
        if head == head.upper():
            continue
        words = [w for w in re.findall(r"[A-Za-zÁÉÍÓÚÑÜáéíóúñü]{4,}", head)]
        if len(words) < 4:
            continue
        caps = sum(1 for w in words if w[0].isupper())
        if caps >= max(3, int(len(words) * 0.6)):
            hits.append(("P31", "encabezado en Title Case: '%s'" % head[:56], i))
    return hits


def check_hedge_stack(text):
    hits = []
    for s in sentences(text):
        low = s.lower()
        n = sum(1 for h in HEDGE_WORDS if h in low)
        if n >= 2:
            hits.append(("P40", "matices apilados (%d) en: '%s'" % (n, s[:64]), 0))
    return hits


def check_budgets(text, profile):
    """Flag labelled copy lines over their platform budget."""
    if profile not in ("ads", "email", "web"):
        return []
    hits = []
    google = "google" in text.lower() or "rsa" in text.lower()
    table = dict(BUDGETS)
    if google:
        table.update(GOOGLE_BUDGETS)
    label_re = re.compile(r"^\s*(?:[-*|]\s*)?(?:\*\*)?\s*([A-Za-zÁÉÍÓÚÑáéíóúñ ]{2,18}?)"
                          r"(?:\*\*)?\s*[:|]\s*(.+?)\s*\|?\s*$")
    for i, line in enumerate(text.split("\n"), 1):
        m = label_re.match(line)
        if not m:
            continue
        label = strip_accents(m.group(1).strip().lower())
        value = m.group(2).strip().strip("*`\"")
        for key, budget in table.items():
            if strip_accents(key) == label:
                if len(value) > budget:
                    hits.append(("BUDGET", "%s: %d caracteres (máx %d) — '%s'"
                                 % (m.group(1).strip(), len(value), budget, value[:48]), i))
                break
    return hits


def scan_text(name, text, profile, lang):
    rules = PROFILE_RULES[profile]
    hits = []
    hits += check_phrases(text, lang)
    if lang == "es":
        hits += check_spain_isms(text)
    hits += check_emdash(text, rules["emdash"])
    mente_hits, _ = check_mente(text, rules["mente"])
    hits += mente_hits
    hits += check_rhythm(text)
    hits += check_triads(text)
    bold_hits, _ = check_bold(text, rules["bold"], profile)
    hits += bold_hits
    emoji_hits, _ = check_emoji(text, rules["emoji"])
    hits += emoji_hits
    hits += check_title_case(text, lang)
    hits += check_hedge_stack(text)
    hits += check_budgets(text, profile)
    return hits


# --------------------------------------------------------------------------------------
# Bundle checks (the ones per-piece scoring cannot see)
# --------------------------------------------------------------------------------------

def copy_body(text):
    """Strip the scaffolding around the copy: headings, quotes, tables, bullets and the
    "**Etiqueta:** valor" metadata lines that a content package carries (Asset, Hashtags,
    Brand check, Humanizalo score). What is left is the prose a reader would actually see."""
    keep = []
    for line in text.split("\n"):
        s = line.strip()
        if not s:
            continue
        if s.startswith(("#", ">", "|", "-", "*", "```", "!")):
            continue
        if re.match(r"^\*\*[^*]+:\*\*", s):
            continue
        keep.append(s)
    return "\n".join(keep)


def bundle_checks(pieces, brand=None):
    """pieces = [(label, text)]"""
    findings = []
    if len(pieces) < 3:
        return findings

    openers = Counter()
    opener_owner = defaultdict(list)
    closers = Counter()
    brand_opens = []
    bodies = []

    for label, text in pieces:
        body = copy_body(text)
        bodies.append((label, body))
        sents = sentences(body)
        if not sents:
            continue
        first = " ".join(sents[0].lower().split()[:4])
        if first:
            openers[first] += 1
            opener_owner[first].append(label)
        last = " ".join(sents[-1].lower().split()[:6])
        if last:
            closers[last] += 1
        if brand and sents[0].lower().lstrip().startswith(brand.lower()):
            brand_opens.append(label)

    for phrase, n in openers.items():
        if n >= 3:
            findings.append(("BUNDLE-P1", "frase ancla repetida como apertura en %d piezas: '%s' (%s)"
                             % (n, phrase, ", ".join(opener_owner[phrase][:4]))))
    for phrase, n in closers.items():
        if n >= 3:
            findings.append(("BUNDLE-P3", "cierre idéntico en %d piezas: '%s'" % (n, phrase)))
    if brand and len(brand_opens) >= 3:
        findings.append(("BUNDLE-P2", "la marca abre %d piezas (%s) — el patrón que un cliente ya "
                                      "rechazó verbatim" % (len(brand_opens),
                                                            ", ".join(brand_opens[:4]))))

    # Repeated 5-grams across pieces, merged into maximal phrases so one repeated sentence
    # reports as one finding instead of a chain of overlapping windows.
    grams = defaultdict(set)
    for label, body in bodies:
        words = re.findall(r"\w+", body.lower())
        for i in range(len(words) - 4):
            grams[tuple(words[i:i + 5])].add(label)
    qualifying = {g: o for g, o in grams.items() if len(o) >= 3}
    by_head = defaultdict(list)
    tails = set()
    for g in qualifying:
        by_head[g[:4]].append(g)
        tails.add(g[1:])
    phrases = []
    for g in qualifying:
        if g[:4] in tails:
            continue  # not the start of its chain
        words, cur, guard = list(g), g, 0
        while cur[1:] in by_head and guard < 60:
            nxt = by_head[cur[1:]][0]
            words.append(nxt[4])
            cur, guard = nxt, guard + 1
        phrases.append((len(qualifying[g]), " ".join(words)))
    phrases.sort(key=lambda x: (-x[0], -len(x[1])))
    for n, phrase in phrases[:5]:
        if len(phrase) > 24:
            findings.append(("BUNDLE-P1", "frase repetida en %d piezas: '%s'" % (n, phrase[:110])))
    if len(phrases) > 5:
        findings.append(("BUNDLE-P1", "(+%d frases repetidas más — revisa el bundle completo)"
                         % (len(phrases) - 5)))

    # structural sameness: same sentence count and same paragraph count
    shapes = Counter()
    for label, body in bodies:
        shape = (len(sentences(body)) // 3, body.count("\n\n") // 2)
        shapes[shape] += 1
    top, n = shapes.most_common(1)[0]
    if n >= max(3, int(len(pieces) * 0.7)):
        findings.append(("BUNDLE-P4", "%d de %d piezas comparten la misma forma estructural — "
                                      "reestructura al menos dos" % (n, len(pieces))))
    return findings


# --------------------------------------------------------------------------------------
# Report
# --------------------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(
        description="Deterministic AI-tell pre-check for content-humanize.")
    ap.add_argument("paths", nargs="+", help="files, directories or '-' for stdin")
    ap.add_argument("--profile", default="social",
                    choices=["social", "ads", "web", "email", "doc"])
    ap.add_argument("--lang", default="auto", choices=["es", "en", "auto"])
    ap.add_argument("--brand", default=None, help="brand name for the bundle check")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    docs = read_paths(args.paths)
    if not docs:
        print("Sin archivos que revisar.", file=sys.stderr)
        return 2

    pieces = []
    for name, text in docs:
        pieces.extend(blocks_of(name, text))

    report = {"profile": args.profile, "pieces": [], "bundle": [], "total_hits": 0}

    for label, text in pieces:
        lang = args.lang if args.lang != "auto" else detect_lang(text)
        hits = scan_text(label, text, args.profile, lang)
        report["pieces"].append({
            "piece": label, "lang": lang, "hits": len(hits),
            "findings": [{"id": h[0], "detail": h[1], "line": h[2]} for h in hits],
        })
        report["total_hits"] += len(hits)

    bundle = bundle_checks(pieces, args.brand)
    report["bundle"] = [{"id": b[0], "detail": b[1]} for b in bundle]
    report["total_hits"] += len(bundle)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1 if report["total_hits"] else 0

    for p in report["pieces"]:
        if not p["hits"] and args.quiet:
            continue
        print("\n%s  [%s]  %d hits" % (p["piece"], p["lang"], p["hits"]))
        if args.quiet:
            continue
        by_id = defaultdict(list)
        for f in p["findings"]:
            by_id[f["id"]].append(f)
        for pid in sorted(by_id):
            items = by_id[pid]
            shown = "; ".join(
                ("L%d " % f["line"] if f["line"] else "") + str(f["detail"]) for f in items[:6])
            more = "  (+%d)" % (len(items) - 6) if len(items) > 6 else ""
            print("   %-9s %s%s" % (pid, shown, more))

    if bundle:
        print("\nBUNDLE (%d piezas)" % len(pieces))
        for bid, detail in bundle:
            print("   %-11s %s" % (bid, detail))

    print("\nTOTAL HITS: %d   ·   perfil: %s   ·   piezas: %d"
          % (report["total_hits"], args.profile, len(pieces)))
    print("Los hits son evidencia, no el score. Vuelve a correrlo despues del rewrite: deben bajar.")
    return 1 if report["total_hits"] else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main())
