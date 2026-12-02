# Cuaderno · Tu GTM, hecho en la sala

**Taller Go-To-Market · Jeremi De La Cruz (GrowthLab)**

**Reglas de la casa:**

- «No sé» es mejor dato que un dato inventado. Si no sabes algo, dilo, y la IA lo marcará como supuesto.
- **Cuida a tus clientes:** antes de pegar mensajes, borra nombres, teléfonos y correos. «Cliente A, dueña de una estética» basta. Tus números (banco, gasto) pueden ir en rangos.

**Trae a la mano:** la descripción de tu producto + lo que tengas de clientes reales o potenciales (WhatsApps, correos, reseñas, notas de llamadas).

---

# Ruta A · Con Claude Code (recomendada)

Vas a usar la skill gratuita **`gtm-md`**: te entrevista, escribe tu `gtm.md` en tu carpeta y lo revisa con 22 checks para que no haya números inventados. Cada lab es un tramo de la skill.

## Paso 0 · Instala la skill (2 min)

Abre Claude Code en la carpeta de tu proyecto y pega:

> Instala la skill gtm-md: descarga la carpeta `skills/gtm-md` del repositorio https://github.com/jeremidelacruz/growthlab-skills y cópiala completa en `~/.claude/skills/gtm-md`. Al terminar, confírmame que existen `SKILL.md` y la carpeta `references`.

Si no aparece al escribir `/gtm-md`, cierra y vuelve a abrir Claude Code.

**Si prefieres hacerlo tú en la terminal:**

Mac o Linux:
```
git clone --depth 1 https://github.com/jeremidelacruz/growthlab-skills /tmp/gls && mkdir -p ~/.claude/skills && cp -r /tmp/gls/skills/gtm-md ~/.claude/skills/
```

Windows (PowerShell):
```
git clone --depth 1 https://github.com/jeremidelacruz/growthlab-skills "$env:TEMP\gls"; New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null; Copy-Item -Recurse -Force "$env:TEMP\gls\skills\gtm-md" "$HOME\.claude\skills\"
```

## Los 5 labs con la skill

**Lab 1 · Las palabras de tu cliente**
> /gtm-md Vamos por partes, como en el taller. Ahora solo la etapa y las palabras de mi cliente (secciones 1 y 2). La descripción de mi producto está en [ruta del archivo, o pégala aquí]. Esta es la evidencia de clientes, sin nombres ni teléfonos: [pégala]. Si ya tengo un GTM Playbook u otro plan, aquí está: [pégalo o escribe «no tengo»]; no me repitas lo que ya contesté ahí. Pregúntame una cosa a la vez y detente al terminar la sección 2.

**Lab 2 · ICP y posicionamiento**
> Sigue con las secciones 3 y 4: mi ICP con disparador, mi buyer persona, el cliente después y tres versiones de mi frase de posicionamiento. Detente al terminar.

**Lab 3 · Canal, precio y números**
> Sigue con las secciones 5, 6 y 7: forma de vender (product-led, sales-led o híbrido), canal, precios a probar, cómo convierto usuarios en dinero (quién paga, en qué momento y cuánto me cuesta cada usuario gratis), valor de vida, CAC máximo y runway. Si mi runway no alcanza para levantar, dímelo primero. Detente al terminar.

**Lab 4 · La prueba de esta semana**
> Sigue con la sección 8: mi prueba de mensaje de esta semana, con su regla de corte. Si ya tengo correos o DMs escritos, usa dos como variantes en lugar de escribir nuevos. Detente al terminar.

**Lab 5 · El playbook**
> Si te pasé un GTM Playbook en el Lab 1, úsalo de base y corrige lo que contradiga mi evidencia; dime qué cambió y por qué. Termina las secciones 9 a 13, corre los checks y guarda todo en `gtm.md` en esta carpeta. Dime qué checks quedaron abiertos.

✅ **Al terminar tienes:** `gtm.md` guardado en tu carpeta. Cualquier tarea futura (tu pitch, tus anuncios, tus correos) puede leerlo directo.

---

# Ruta B · En cualquier chat (ChatGPT, Gemini o Claude.ai)

**Cómo se usa:** abre **una sola conversación** y pega los prompts en orden, todos en esa misma conversación, para que la IA no pierda lo que ya le contaste. Donde veas `[corchetes]`, pon lo tuyo. Si una respuesta se corta a la mitad, escribe **«continúa»**. **Si ya corriste otro prompt de GTM** (por ejemplo, un GTM Playbook), sigue en **esa misma conversación**: la IA ya tiene tus respuestas y no te las vuelve a pedir.

---

## Lab 1 · Las palabras de tu cliente (14 min)

> Eres mi estratega de go-to-market. Vamos a construir mi `gtm.md` paso a paso en esta conversación. Regla dura en todo lo que hagamos: no inventes cifras ni afirmaciones; si falta un dato, márcalo como [SUPUESTO] y dime qué pregunta lo resolvería. Si en esta conversación ya hay un plan o playbook de GTM, úsalo: no me repitas preguntas que ya contesté y enfócate en contrastarlo con la evidencia de mis clientes.
>
> Mi punto de partida. Esta es la descripción de mi producto: [pégala]. Esta es la evidencia de clientes que tengo, sin nombres ni teléfonos: [pega mensajes, reseñas, notas; si no tienes, escribe «no tengo evidencia todavía»].
>
> Dime: (1) en qué etapa estoy: antes de lanzar, primeros clientes o segmento nuevo; (2) el problema **con las palabras literales** del cliente, entre comillas; (3) el **evento que dispara** la búsqueda de una solución; (4) qué usa hoy en lugar de mi producto; (5) las objeciones que aparecen. Si no hay evidencia, dímelo claro y dime a quién debería entrevistar esta semana.

✅ **Al terminar tienes:** el dolor con palabras reales de tu cliente y el evento que lo dispara.

**La pregunta que hay que hacerle a tus clientes:** «¿Por qué me compraste a mí y no a la competencia?» Luego: «¿Qué casi te detuvo?» y «¿A quién más viste?». Si nunca la has hecho, esta semana haz 5 llamadas con esa pregunta. **Hazlas tú**, no las delegues: al principio son pocos clientes, así que habla con todos.

---

## Lab 2 · Tu ICP y tu posicionamiento (15 min)

> Ahora mi ICP. Pregúntame UNA cosa a la vez (máximo 4): quién fue mi último cliente (o la última persona que me dijo que tenía este problema) y qué le acababa de pasar; quién siente el dolor, quién decide y quién paga; y si alguien que no esperaba me compró o se interesó por su cuenta, y por qué.
>
> Luego escribe: (1) mi ICP **con disparador**: quién es, qué evento lo dispara y dónde lo encuentro esta semana; (2) mi buyer persona: quién siente el dolor, quién decide y quién paga; (3) **el cliente después**: en quién se convierte con mi producto, no lo que hace mi producto; (4) tres versiones de mi frase de posicionamiento con esta forma: «Para [quién] que [lo que le acaba de pasar], [producto] es [qué es] que [resultado que se puede medir]. A diferencia de [lo que usa hoy y le falla], [por qué tú sí]» (plantilla de Geoffrey Moore).

✅ **Al terminar tienes:** una frase de posicionamiento elegida (subráyala).

---

## Lab 3 · Canal, precio y tus números (15 min)

> Ahora canal y números. Pregúntame UNA cosa a la vez, solo lo que todavía no sepas: de dónde vino cada cliente que me ha pagado (o, si no he lanzado, dónde encontré a la gente con la que hablé); cuántos me compraron por su cuenta, cuántos vienen de mi familia, amigos o red, y cuántos fueron venta forzada; cuánto cobro o pienso cobrar, cuánto me cuesta entregar y cómo me compran (cada mes, varias veces al año o una sola vez); cuánto tengo en el banco, cuánto gasto al mes, cuándo pienso levantar y cuánto creo que tarda levantar (acepto rangos).
>
> Luego escribe: (0) mi **forma de vender**: product-led (el producto se prueba y se vende solo: prueba gratis, freemium, autoservicio), sales-led (una persona acompaña la venta) o híbrido, y por qué; y si hay datos, qué dicen: si me compran y se van es un problema de producto, si lo usan y lo aman pero casi nadie compra es un problema de mensaje; (1) mi **canal principal**: si ya vendí, el que ya me dio un cliente de pago; si no, el canal **candidato** donde encuentro a mi comprador en su momento de dolor, a mano, esta semana; los demás son experimentos; (2) los precios que voy a **probar** (dos opciones si tiene sentido) y **mi paso 2: cómo convierto usuarios en dinero**: quién paga, en qué momento decide pagar, qué se queda gratis y cuánto me cuesta cada usuario gratis (ese costo cuenta en mi CAC); (3) mi valor de vida del cliente según cómo me compran: suscripción = ticket × margen × meses; recompra = ticket × margen × compras al año × años; compra única = ticket × margen; y mi **CAC máximo** (ese valor ÷ 3), marcando qué datos son supuestos; (4) mi **runway** en meses y cuánto me queda cuando empiece a levantar: si es menos de lo que tarda levantar, dímelo primero que nada; (5) mi tracción separada por origen.

✅ **Al terminar tienes:** canal principal, precios a probar, tu CAC máximo y tu runway. **El número más útil hoy es el CAC máximo:** es lo más que puedes gastar para conseguir un cliente.

---

## Lab 4 · Tu prueba de mensaje de esta semana (12 min)

> Ahora la prueba de esta semana. Elige conmigo UNA: outbound en frío, anuncios A/B, landing falsa o pitch en vivo (puerta por puerta, llamadas). Si no he lanzado o casi no tengo ventas, prioriza lo que se hace a mano y no escala, y no metas dinero a anuncios hasta que algo se repita. Escribe: (1) dos variantes de mi propuesta de valor para el mismo ICP (si ya tengo correos o DMs escritos, toma dos de ellos como variantes); (2) qué mido exactamente; (3) presupuesto o volumen, sin pasar de mi CAC máximo; (4) **la regla de corte, escrita antes de empezar**: cuándo paro y qué concluyo si falla; (5) cómo compruebo que la medición funciona antes de gastar.

✅ **Al terminar tienes:** una prueba con fecha, métrica y regla de corte. **Ojo:** una prueba sin regla de corte no es prueba, es gasto.

---

## Lab 5 · Tu gtm.md (22 min)

> Si en esta conversación ya hay un GTM Playbook, o lo pego aquí: [pégalo o escribe «no tengo»], úsalo de base y corrige lo que contradiga las palabras de mi cliente o lo que trabajamos aquí; al final dime qué cambió y por qué.
>
> Con todo lo que trabajamos en esta conversación, escribe mi `gtm.md` completo en español de México. Antes, pregúntame UNA cosa a la vez solo lo que falte (máximo 3): cuántas horas a la semana puedo vender de verdad, quién contesta un lead nuevo y en cuánto tiempo, y el idioma de mis compradores. Si mi runway no alcanza para levantar, ponlo como alerta al principio del archivo. Incluye: (1) punto de partida y tracción separada por origen; (2) el comprador con sus palabras; (3) ICP con disparador y buyer persona; (4) posicionamiento y «el cliente después»; (5) forma de vender (product-led, sales-led o híbrido), diagnóstico de producto contra mensaje y canal; (6) precios a probar y monetización (quién paga y cuándo); (7) valor de vida, CAC máximo y runway, con su estatus (verificado o hipótesis); (8) la prueba de esta semana con su regla de corte; (9) quién contesta los leads, preguntas de discovery y las 5 objeciones con su respuesta; (10) 3 correos en frío, 2 DMs y un guion de llamada con las palabras literales de mi cliente; (11) una semana de muestra y un calendario de 90 días a mi ritmo real, con una condición para pasar de un bloque al siguiente; (12) la tabla de supuestos con la pregunta que resuelve cada uno; (13) un resumen listo para mi pitch deck. No inventes cifras: lo que falte va como [SUPUESTO]. Si no cabe en una respuesta, divídelo y espera a que te diga «continúa».

✅ **Al terminar tienes:** tu `gtm.md`: tu playbook corregido con la evidencia de tus clientes. **Guárdalo (cópialo a un documento): es tu plan para las próximas semanas.**

---

## Checklist de salida

- [ ] Frase de posicionamiento: qué reemplazas y qué resultado medible prometes
- [ ] Canal principal (validado o candidato) y precios a probar
- [ ] CAC máximo y runway en meses
- [ ] Una prueba de mensaje para esta semana, con regla de corte
- [ ] `gtm.md` guardado

**¿Usas Claude Code?** La versión completa es la skill gratuita **`gtm-md`** de GrowthLab: te entrevista, escribe tu `gtm.md` y revisa con 22 checks que no haya números inventados. Está en [github.com/jeremidelacruz/growthlab-skills](https://github.com/jeremidelacruz/growthlab-skills).

---

## A mano (si no hay laptop o no hay red)

**El dolor, con las palabras de mi cliente:** «______________________________________________»

**Lo que dispara la búsqueda:** ______________________________________________

**Mi frase:** Para ______________ que ______________, ______________ es el ______________ que ______________. A diferencia de ______________, ______________.

**Mi canal (validado / candidato):** ______________________________

**Precios a probar:** A $__________ · B $__________

**Valor de vida:** $\_\_\_\_\_\_\_\_ × \_\_\_\_% de margen × \_\_\_\_\_\_\_\_ = $\_\_\_\_\_\_\_\_ → **CAC máximo** (÷ 3) = $\_\_\_\_\_\_\_\_

**Runway:** $________ ÷ $________ al mes = ______ meses · al empezar a levantar me quedan ______ meses

**Mi prueba de esta semana:** ______________________________ · **Regla de corte:** ______________________________

*Jeremi De La Cruz · GrowthLab · growthlab.mx*
