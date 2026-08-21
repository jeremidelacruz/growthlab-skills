# The 40 patterns — es-MX lane

The default pattern library. `humanizalo` ships these in English only; this is the translated and
adapted version, with the tells that show up in Spanish and do not exist in English (pasiva refleja
with `se`, doublets, Title Case in headings) added as first-class patterns.

IDs match the English lane (`patterns-en.md`) so a finding reads the same in both languages.

---

## Category A · Inflación de contenido (P01–P08)

| ID | Patrón | Señales en es-MX |
|----|--------|------------------|
| P01 | Inflación de importancia | "un momento clave", "un antes y un después", "juega un papel fundamental", "representa un hito", "es un testimonio de", "no es casualidad que" |
| P02 | Name-dropping de notoriedad | Listar medios o instituciones sin decir qué dijeron: "reconocido por medios como Forbes, Expansión y El Financiero" |
| P03 | Análisis superficial en gerundio | "simbolizando", "reflejando", "demostrando", "consolidando", "posicionando", "permitiendo así", "logrando con ello" |
| P04 | Lenguaje promocional | "innovador", "disruptivo", "de vanguardia", "revolucionario", "robusto", "integral", "de primer nivel", "líder del mercado", "soluciones integrales", "impresionante", "vibrante" |
| P05 | Atribuciones vagas | "los expertos coinciden", "estudios demuestran", "según reportes de la industria", "se sabe que", "muchos afirman" |
| P06 | Sección formulaica de retos | "A pesar de los desafíos, [X] continúa creciendo / consolidándose / abriéndose paso" |
| P07 | Conclusión positiva genérica | "el futuro es prometedor", "sin duda seguirá creciendo", "las oportunidades son enormes", "solo queda esperar lo mejor" |
| P08 | Declarativa vaga | "las razones son estructurales", "las implicaciones son enormes", "lo que está en juego es mucho", "el impacto es innegable" |

**Fix:** cada una se reemplaza por un dato concreto, una fuente con nombre o un mecanismo
explicado. Si no puedes ser específico, la oración se corta. No se sustituye una vaguedad por otra.

---

## Category B · Vocabulario (P09–P14)

### P09 · Vocabulario de IA en español

| Evitar | Usar |
|--------|------|
| potenciar | subir, mejorar, aumentar (o el verbo concreto) |
| optimizar | ajustar, afinar, mejorar |
| maximizar | sacarle más, subir al máximo |
| impulsar | empujar, subir, hacer crecer |
| fortalecer | reforzar |
| clave / crucial / fundamental / esencial | importante (con moderación) o cortar |
| profundizar / adentrarnos en | ver, revisar, entrar en |
| panorama / landscape | mercado, categoría, situación |
| ecosistema | sistema, conjunto, o nombrar las partes |
| sinergias | cooperación, trabajar juntos |
| holístico / integral | completo, o cortar |
| robusto | sólido, fuerte, confiable |
| innovador / disruptivo / de vanguardia | decir qué hace distinto |
| estratégico (como adjetivo de relleno) | cortar |
| solución / soluciones | el producto o el servicio, con su nombre |
| experiencia fluida / sin fricciones | describir qué pasa, o cortar |
| apalancar | usar |
| en aras de | para |
| destacar / subrayar / resaltar (como muletilla) | cortar |
| aprovechar al máximo | usar bien, o cortar |
| transformar / transformación | decir qué cambió |
| valor agregado | el beneficio concreto |
| a medida / personalizado | decir qué se ajusta |

### P10 · Evitación de la cópula

El modelo huye de `es` y `tiene`. En español los sustitutos suenan a boletín de prensa.

| IA escribe | Persona escribe |
|-----------|-----------------|
| funge como | es |
| se erige como | es |
| se posiciona como | es |
| se consolida como | es |
| constituye | es |
| representa | es |
| cuenta con | tiene |
| dispone de | tiene |
| ostenta | tiene |
| alberga | tiene |
| brinda / otorga | da |

### P11 · Adverbios

**Matar (pila de intensificadores `-mente`):** realmente, verdaderamente, sumamente, extremadamente,
altamente, ampliamente, notablemente, significativamente, considerablemente, básicamente,
esencialmente, literalmente, simplemente, prácticamente, definitivamente, indudablemente,
absolutamente, totalmente, completamente, increíblemente.

**Conservar (son estructurales en español, no relleno):** ya, todavía, apenas, casi, aún, siempre
(cuando es literal), nunca (cuando es literal), hoy, mañana.

**Regla:** si termina en `-mente` y la oración se sostiene sin él, se va. Si es un adverbio corto
que cambia el significado (`ya`, `apenas`), se queda.

### P12 · Jerga de negocio (MX)

| Evitar | Usar |
|--------|------|
| llevar al siguiente nivel | mejorar, crecer (y decir cuánto o en qué) |
| romper paradigmas | cambiar cómo se hace |
| generar / agregar valor | el beneficio concreto |
| mover la aguja | cambiar el resultado |
| poner sobre la mesa | proponer, plantear |
| cerrar el círculo | terminar, cerrar |
| estar en la misma página | estar de acuerdo |
| hacer sinergia | trabajar juntos |
| tomar acción | actuar, hacer |
| ganar-ganar | conviene a los dos |
| escalar (sin objeto) | decir qué escala y hasta dónde |
| a nivel de | en |
| en términos de | sobre, para |
| el día a día | la operación (o cortar) |
| stakeholders | nombrar a quién |
| mejores prácticas | lo que funciona |

### P13 · Extremos perezosos

todos · todo · siempre · nunca · nadie · ninguno · cada · el 100% · absolutamente todos

**Fix:** "la mayoría", "casi siempre", "rara vez", o describir el caso concreto que sí conoces.

### P14 · Binomios y pares fijos

El equivalente español del par con guion. Tres o más en un texto corto es una firma de IA.

- clara y concisa · rápida y eficiente · simple y sencillo · ágil y flexible
- fácil y rápido · seguro y confiable · práctico y funcional
- orientado a resultados · basado en datos · de punta a punta · en tiempo real
- a largo plazo · de alto impacto · hecho a la medida · de 360 grados

**Fix:** deja uno de los dos adjetivos. El segundo casi nunca agrega información.

---

## Category C · Estructura (P15–P26)

### P15 · Contrastes binarios

- "No se trata de X. Se trata de Y."
- "No es X, es Y."
- "La pregunta no es X, es Y."
- "Deja de ser X para convertirse en Y."
- "No porque X, sino porque Y."
- "Más que X, es Y."

**Fix:** di Y. La negación de X no aporta nada y el lector ve venir el giro desde la primera palabra.

### P16 · Listado negativo

- "No es una agencia. No es un software. Es X."
- "No fue suerte. No fue el presupuesto. Fue el método."

**Fix:** di la última. El lector no pidió la pasarela.

### P17 · Fragmentación dramática

- "[Sustantivo]. Así de simple."
- "Punto." / "Y ya." / "Nada más." / "Eso es todo."
- "Una palabra: X."
- "X. Y Y. Y Z."

**Fix:** oraciones completas. Si la idea necesita fragmentos para sentirse importante, no es
suficientemente importante.

### P18 · Preguntas retóricas de arranque

- "¿Y si te dijera que…?"
- "¿Sabías que…?"
- "¿Alguna vez te ha pasado que…?"
- "Piénsalo un momento."
- "Déjame explicarte." / "Te lo pongo así:"

**Fix:** haz la afirmación. Una pregunta de gancho puede quedarse en el hook de un post, pero
solo una por pieza y nunca respondida en la oración siguiente.

### P19 · Agencia falsa

Objetos inanimados haciendo verbos humanos. El modelo lo usa para no nombrar al actor.

| IA escribe | Lo que de verdad pasa |
|-----------|----------------------|
| los datos nos dicen | alguien los leyó y concluyó |
| el mercado premia | los compradores pagan por |
| la industria evoluciona | las empresas cambian lo que hacen |
| la tecnología permite | alguien construyó una herramienta que te deja |
| el algoritmo decide | Meta/Google reparte impresiones según |
| la estrategia se construye | tú (o el equipo) la arman |
| una queja se convierte en mejora | alguien lo arregló |
| la cultura cambia | la gente cambia lo que hace |

**Fix:** nombra al humano. Usa `tú` para sentar al lector en la silla del actor.

### P20 · Narrador a distancia

- "Nadie lo diseñó así."
- "Esto pasa porque…"
- "La gente tiende a…"
- "Es común que las empresas…"
- "Existe la tendencia a…"
- "Históricamente, el sector…"

**Fix:** mete al lector al cuarto. "No te sientas un día a decidir esto" gana a "nadie lo diseñó así".

### P21 · Pasiva y pasiva refleja (`se`)

**El tell estructural número uno del español generado por IA.** El inglés usa pasiva; el español
usa el impersonal con `se`, y el modelo abusa de él porque le evita nombrar al responsable.

| IA escribe | Persona escribe |
|-----------|-----------------|
| se recomienda | te recomendamos / hazlo así |
| se sugiere | te sugerimos |
| se debe considerar | considera |
| se realizó / se llevó a cabo | hicimos / el equipo hizo |
| se implementaron cambios | cambiamos X |
| fue aprobado por | aprobamos |
| se puede observar que | mira cómo / ves que |
| se espera que | esperamos |

**Fix:** busca al actor y ponlo al frente. Si el actor eres tú, dilo. Si es el cliente, háblale
de `tú`.

### P22 · Paralelismos negativos

- "No solo X, sino también Y."
- "Más allá de X, está Y."
- "No es únicamente X; es Y."

**Fix:** si Y es el punto, empieza por Y.

### P23 · Regla de tres forzada

- "clara, concisa y contundente"
- "planear, ejecutar y medir"
- "innovación, calidad y compromiso"
- Tres viñetas donde dos serían honestas
- Tres adjetivos antes del sustantivo

**Fix:** dos ganan a tres. Un ejemplo fuerte gana a tres débiles. Si de verdad hay tres cosas
(tres fases de campaña, tres entregables), quedan las tres — el patrón es sobre triadas
*forzadas*, no sobre contar.

### P24 · Variación elegante (ciclado de sinónimos)

El modelo evita repetir palabras y termina llamando a lo mismo de tres formas distintas en tres
oraciones seguidas: "la empresa" → "la compañía" → "la firma" → "la organización". O
"el cliente" → "el usuario" → "el consumidor".

**Fix:** repite el sustantivo o usa un pronombre. En español la repetición del término correcto
es más natural que el sinónimo forzado.

### P25 · Rangos falsos

- "desde startups hasta corporativos"
- "desde la planeación hasta la ejecución"
- "desde lo estratégico hasta lo táctico"

**Fix:** di el caso que de verdad estás describiendo.

### P26 · Monotonía rítmica

**Señales:**
- Tres oraciones seguidas con largo casi idéntico (±3 palabras)
- Todos los párrafos cerrando con una frase corta de remate
- Conectores de arranque en serie: "Ahora bien," · "Dicho esto," · "En este sentido," · "Así,"
- Preguntas respondidas en la oración inmediatamente siguiente
- Todos los párrafos con la misma estructura (afirmación, evidencia, implicación)

**Fix:** varía el largo a propósito. Una oración corta. Luego una que se toma su tiempo antes de
aterrizar. Rompe la simetría en al menos dos lugares por pieza.

---

## Category D · Formato (P27–P31)

### P27 · Raya y guion largo

En inglés la regla del fork es tolerancia cero. En español la raya es puntuación legítima
(diálogo, inciso). La regla calibrada:

- Máximo **una** raya por párrafo
- **Cero** en copy de anuncios y microcopy (no sobreviven al truncado ni al render)
- Nunca como sustituto de decidir dónde termina la oración
- Cadenas de dos o más rayas en un párrafo: siempre se reescriben

### P28 · Negritas

- Formato de lista "**Término:** explicación" repetido hacia abajo
- Negrita en cada término importante del párrafo

**Fix:** una idea en negrita por bloque, máximo. En caption de redes, casi siempre cero
(Instagram ni siquiera renderiza markdown).

### P29 · Emojis

Decorativos en encabezados o como viñetas. En caption de redes se permiten según el `tono` del
cliente: 1–2 máximo, nunca como bullet, nunca en copy de anuncio salvo que la marca lo use.

### P30 · Comillas

Consistencia dentro de la pieza. Comillas latinas « » son sesgo de España: en es-MX usa " " o
“ ”, una sola convención por documento. Comillas rectas en código y en cualquier campo que se
pegue a una plataforma.

### P31 · Mayúsculas de Título

**Tell más fuerte en español que en inglés**, porque el Title Case es convención inglesa y en
español simplemente no existe.

- IA: "Cómo Hacer Marketing Digital Para Tu Negocio"
- Persona: "Cómo hacer marketing digital para tu negocio"

Solo la primera palabra y los nombres propios.

---

## Category E · Artefactos de comunicación (P32–P40)

### P32 · Artefactos de chatbot

"¡Claro!" · "¡Por supuesto!" · "¡Excelente pregunta!" · "Espero que esto te ayude" ·
"Avísame si necesitas algo más" · "Con gusto te ayudo" · "Estoy aquí para ayudarte" ·
"¡Me alegra que preguntes!"

**Fix:** cortar. El texto se sostiene solo.

### P33 · Disclaimers de corte de conocimiento

"hasta mi última actualización" · "según la información disponible" · "es posible que los detalles
hayan cambiado" · "al momento de escribir esto" · "no tengo acceso a datos en tiempo real"

**Fix:** afirma con fuente y fecha, o no lo afirmes.

### P34 · Tono adulador

"excelente punto" · "muy buena observación" · "gran pregunta" · suavizar cada crítica con elogio
previo · estar de acuerdo con dos cosas contradictorias.

**Fix:** sé directo. "Este enfoque tiene un problema" gana a "aunque es un enfoque fantástico,
quizá haya áreas menores de mejora".

### P35 · Carraspeo (aperturas que no dicen nada)

"Aquí va la cosa:" · "La verdad incómoda es que" · "Seamos honestos:" · "Te voy a ser sincero:" ·
"Vamos a hablar de" · "Hablemos de" · "La realidad es que" · "Lo que pocos te dicen" ·
"Déjame contarte algo"

**Regla:** si puedes borrar la primera oración del párrafo y no pierdes nada, bórrala.

### P36 · Muletillas de énfasis

"Punto." · "Así de simple." · "Que eso cale." · "Léelo otra vez." · "Y esto importa porque" ·
"No te confundas" · "Ojo con esto" · "Y no es exageración"

**Regla:** si el punto es fuerte no necesita "que eso cale". Si es débil, no lo salva.

### P37 · Meta-comentario

"En este artículo veremos" · "Como veremos más adelante" · "Te explico paso a paso" ·
"Antes de entrar en materia" · "Ahora que ya vimos X, pasemos a Y" · "Spoiler:" · "Pista:" ·
"Pero eso es tema de otro post"

**Fix:** borra el anuncio y entrega el contenido. El lector ve la estructura solo.

### P38 · Énfasis performativo

"de verdad" · "te lo prometo" · "esto es genuinamente difícil" · "esto sí importa" · "en serio" ·
"y esto es lo interesante"

**Fix:** muestra la dificultad describiéndola. No la anuncies.

### P39 · Frases de relleno

| Relleno | Reemplazo |
|---------|-----------|
| con el fin de | para |
| debido al hecho de que | porque |
| en este momento / en la actualidad | ahora |
| tiene la capacidad de | puede |
| es importante mencionar que | (cortar) |
| cabe destacar que | (cortar) |
| vale la pena señalar | (cortar) |
| hoy en día / en el mundo actual / en la era digital | (cortar) |
| en el dinámico mundo de | (cortar) |
| a la hora de | al |
| en lo que respecta a | sobre |
| por otro lado | pero |
| de alguna manera / en cierto sentido | (cortar) |
| el hecho de que | que |
| a nivel de | en |
| en base a | según / con base en |
| en última instancia | (cortar) |
| en conclusión | (cortar y cerrar con la idea) |
| sin duda alguna | (cortar y afirmar) |

### P40 · Hedging excesivo

"podría llegar a ser" · "quizá tal vez" · "es posible que en algunos casos pudiera" ·
"en cierta medida podría considerarse"

**Fix:** un solo matiz por afirmación, y solo cuando la incertidumbre es real. "Probablemente X"
está bien. "Podría quizá llegar a ser X en algunos casos" no.

**Matiz honesto que sí se queda:** en el perfil `doc`, un reporte que exagera certeza para
subir en Directness es peor que uno que matiza con precisión. Ver la sección
"When NOT to apply a rule" del SKILL.md.
