*Español · [English](f1-valorant-inteligencia-competitiva_EN.md)*

# NIVEN: la Fórmula 1 y VALORANT como problemas de inteligencia competitiva

**Informe bilingüe de investigación · 2 de diciembre de 2026**
**Alcance:** comparación conceptual para [NIVEN](https://github.com/annatchijova/niven), el proyecto del hackathon Cloud9 × JetBrains. Este informe describe análisis propuestos, no funcionalidades ya implementadas. El [README](https://github.com/annatchijova/niven/blob/main/README.md) del repositorio dice explícitamente que el proyecto está en fase de concepto.

---

## 1. La comparación, desde cero

Si conocés la Fórmula 1, podés pensar los esports como la competencia profesional organizada alrededor de un videojuego. VALORANT es el **juego**; las competencias profesionales son los **torneos**; Cloud9 es una **organización** que reúne planteles, entrenadores y analistas. Una partida enfrenta a dos equipos de cinco personas. En cada ronda uno ataca y otro defiende: los atacantes buscan instalar un dispositivo llamado *Spike* y lograr que detone; los defensores intentan impedirlo o desactivarlo. Antes de cada ronda hay una compra de armas y habilidades con créditos limitados. Al cabo de doce rondas se intercambian los lados. Riot explica estas bases en su [guía oficial](https://playvalorant.com/en-gb/news/announcements/beginners-guide/).

El piloto juega VALORANT menos de lo que un piloto de F1 juega a un videojuego: es una comparación de **funciones profesionales**, no de experiencia física. En ambos hay personas que ejecutan, un cuerpo técnico que prepara estrategias, rivales que observan, recursos limitados, reglas y un historial que condiciona la siguiente decisión. El torneo de Cloud9 pide expresamente herramientas de *scouting* y preparación para entrenadores de VALORANT y Game Changers, y ofrece datos oficiales de esports de GRID; [la descripción del hackathon](https://cloud9.devpost.com/) permite innovaciones propias además de sus dos modelos sugeridos.

| Concepto de F1 | Traducción útil a VALORANT | Qué conserva / qué pierde |
|---|---|---|
| Escudería y cuerpo técnico | Organización, plantel, coach y analista | La preparación profesional es comparable; la unidad de ejecución es un equipo de cinco jugadores simultáneos. |
| Piloto y auto | Jugador, agente elegido, arma, habilidades y coordinación | No existe un único "auto": hay composición de cinco agentes y decisiones distribuidas. |
| Circuito | Mapa | Cambian geometría y rutas; en VALORANT cambian además los sitios, las líneas de visión y la selección de agentes. |
| Gran Premio / fin de semana | Serie competitiva contra un rival | Sirve para pensar la preparación; una serie puede incluir varios mapas, con formato fijado por el torneo. |
| Vuelta | Ronda | Ambas producen observaciones sucesivas; una ronda cambia créditos, armas disponibles, bajas, ultimativas y marcador. Una vuelta no reinicia el estado de la carrera. |
| Estratega en el muro | Coach y analista entre partidas | La intervención y los datos permitidos durante la competencia dependen de las reglas; NIVEN se orienta al análisis previo al encuentro. |
| Tiempo, neumáticos, combustible | Posición, uso de habilidades, compra, supervivencia, control de zonas | Son **variables de decisión**, no unidades físicas intercambiables. |
| Telemetría propia y cronometraje de rivales | Datos de la propia partida, grabaciones y eventos de partidas profesionales | Lo ocurrido, lo visto por un jugador y lo que sabía el analista son tres objetos distintos. |
| Clasificación | Preparación y decisiones previas al mapa, solo parcialmente | No hay una sesión pública de VALORANT que equivalga a Q1/Q2/Q3 y revele un "tiempo máximo" de cada equipo. |
| Parada en boxes | Cambio de compromiso estratégico, solo como metáfora | No existe una parada que reponga en mitad de la ronda el armamento de los cinco jugadores. |

**La idea que sí se traslada:** el problema del ingeniero que ve una vuelta lenta y se pregunta "¿auto lento, neumático usado, combustible, tráfico, programa de pruebas o rendimiento deliberadamente oculto?" es estructuralmente el del analista de NIVEN que ve una defensa pasiva y pregunta "¿debilidad, ahorro, plan de retoma, cebo o ruido?". La observación sola no identifica la causa.

## 2. Qué estudia NIVEN

Según su [README](https://github.com/annatchijova/niven/blob/main/README.md), NIVEN pretende ser una plataforma de inteligencia competitiva para cuerpos técnicos. Su pregunta no es solo qué ocurrió, sino **qué explicaciones rivales sobreviven a la evidencia**. También invierte el telescopio: si nosotros podemos inferir algo a partir del historial público del rival, ¿qué podría inferir él de nosotros? El repositorio distingue un futuro motor de inteligencia, otro de contrainteligencia y una salida que muestre evidencia a favor, en contra y abstención cuando no se puede decidir. Un LLM, si se usa, narraría un resultado ya calculado.

El ejemplo central del README: un equipo cede temprano el mismo sitio varias rondas. Cuatro explicaciones compiten: (1) no puede defenderlo bien; (2) preserva recursos o prepara una retoma; (3) quiere acostumbrarnos a entrar ahí para castigarnos después; (4) el patrón es variación casual en una muestra pequeña. La distinción no surge de contar cuántas veces cedió el sitio. Necesita contexto y observaciones que tengan distinta probabilidad bajo cada hipótesis.

**En F1:** tres tandas lentas de FP2 pueden reflejar ritmo real bajo, carga de combustible elevada, un compuesto distinto, una prueba aerodinámica o una decisión de ocultar rendimiento. [Bernie Collins explica](https://www.formula1.com/en/latest/article/essential-guide-how-to-read-bahrain-pre-season-testing-with-f1-strategy.2CkqwrzR0PSA013BRRnOQR.2CkqwrzR0PSA013BRRnOQR) que el combustible, el compuesto, la masa, el modo de motor, la hora y el estado de la pista dificultan deducir el rendimiento real de los tiempos de pruebas. "Correlación de tiempos" no equivale a "intención de engañar".

## 3. Información asimétrica: quién ve qué y cuándo

En F1, las vueltas, sectores, posiciones y elección visible de neumáticos permiten seguir al rival. Cada escudería tiene además datos internos de su propio auto y modelos de desgaste; el observador externo no conoce con precisión la carga de combustible ni todos los parámetros que explican una vuelta de pruebas. El desgaste real de los neumáticos adversarios se **estima** a partir del rendimiento y el contexto; no es una variable mental secreta que se pueda leer directamente. Una parada es visible en cuanto sucede, pero la intención previa y el contrafáctico de no parar siguen abiertos.

En VALORANT hay varias perspectivas: (a) lo que efectivamente pasó en el servidor, (b) lo que cada jugador pudo ver u oír en ese momento, (c) lo que mostró una transmisión o VOD, y (d) lo que registra un conjunto de datos de eventos. El documento del repositorio sobre [dominio y perfilamiento](https://github.com/annatchijova/niven/blob/main/docs/investigacion/dominio-hackathon-y-perfilamiento.md) **reporta**, para el conjunto GRID del hackathon, eventos de habilidades, posiciones y economía, junto con ausencias de visión, sonido y comunicaciones. Es una descripción del documento del proyecto; aquí no reproduje ni validé el conjunto de datos. Aun cuando un registro permita reconstruir la trayectoria real, eso no prueba qué sabía el rival ni qué información circuló por voz.

Tres preguntas distintas requieren tres modelos distintos: **¿qué hizo?**, **¿qué podía inferir un observador con las señales que vio entonces?**, **¿qué podría inferir hoy un analista con una grabación retrospectiva?** Una superposición que muestra a todos en retrospectiva no debe convertirse, sin prueba, en el campo visual del rival durante la ronda.

## 4. FP2, clasificación y sandbagging: donde Claude acierta y donde hay que ajustar

*Sandbagging* es bajar deliberadamente el rendimiento **aparente** para ocultar el rendimiento posible. El [glosario de F1](https://www.formula1.com/en/latest/article/f1-glossary-p-t.GBhLQtpeu9b8LrK5VM0F1) lo ubica habitualmente en ensayos de pretemporada o prácticas, con ejemplos como más peso o una configuración de potencia conservadora. En cambio, **correr liviano** suele mejorar la vuelta y puede hacer parecer más rápido al auto: la frase "Red Bull corriendo liviano en FP2 para esconder el ritmo" invierte el efecto habitual del combustible. Además, no hay base para atribuirle a Red Bull ese episodio particular sin una prueba concreta.

La clasificación merece un capítulo separado. En Q1 o Q2 un equipo fuerte puede hacer solo lo necesario para avanzar, ahorrando un juego de neumáticos o evitando una segunda salida; [F1 documentó ese cálculo](https://www.formula1.com/en/latest/article/what-the-teams-said-qualifying-in-qatar-2026.4edXRsCozPVWBb7op3mc7S). Eso es **gestión del recurso y del umbral de eliminación**. La vuelta más rápida de Q3 afecta la posición de largada, así que ocultar ritmo tiene un costo deportivo mucho más directo. Una mejora tardía entre Q1 y Q3 tampoco demuestra engaño: pueden haber cambiado neumático, pista, temperatura, tráfico o ejecución. Si se usa la analogía en una slide, conviene hablar de **prácticas y pretemporada** para ocultación, y de **ahorro de neumáticos en Q1/Q2** para gestión de recursos.

¿Cuál sería el análogo en VALORANT? No es perder una ronda a propósito. Una hipótesis más prudente es **mostrar repetidamente una versión de una defensa o de una entrada**, conservando una variante hasta un momento de mayor valor. Pero también existen explicaciones ordinarias: economía distinta, rival que atacó otra zona, composición, mapa, instrucción de retoma, error. En una partida profesional observada, sacrificar rondas por desinformación futura puede resultar carísimo; hay que mostrar evidencia excepcional antes de atribuir esa intención. Un *scrim* privado podría ofrecer incentivos distintos y tampoco es observable automáticamente por NIVEN.

### Costly signal no significa "cualquier acción que gasta algo"

En la señalización de [Spence](https://doi.org/10.2307/1882010), una señal separa tipos si el costo de emitirla difiere lo suficiente entre ellos y altera lo que el observador cree. Una vuelta deliberadamente lenta podría ocultar rendimiento, pero un auto lento también puede producirla sin esfuerzo: **la lentitud por sí sola es una señal agrupadora**. Mostrar una vuelta muy rápida puede exigir un auto veloz y decisiones costosas, pero la carga baja de combustible puede imitar parte de ese resultado. Hay que definir tipo oculto, señal observada, destinatario, costo para cada tipo, creencias y respuesta del destinatario.

En VALORANT, gastar una habilidad puede costar créditos o una oportunidad futura; mostrar presencia cerca de A puede costar tiempo, posición o riesgo. La misma acción puede tener valor táctico inmediato aunque no esté diseñada para "mandar un mensaje". Llamarla *cheap talk* requiere que el mensaje sea prácticamente sin costo y no vinculante, algo que **no** se deduce de que una ruta parezca sencilla. [Crawford y Sobel](https://www.haverford.edu/sites/default/files/CrawfordSobel1982.pdf) analizan comunicación estratégica sin costo directo; no toda conducta visible es comunicación de ese tipo. [Akerlof](https://academic.oup.com/qje/article/84/3/488/1896241) ayuda a formular la asimetría de calidad, pero su mercado de autos usados no convierte automáticamente un patrón deportivo en "selección adversa".

## 5. Undercut y overcut: decisión temporal y estado latente

El [undercut](https://www.formula1.com/en/latest/article/f1-glossary-u-z.5JSlDsnyvYmbK0TCjTs7KB) es parar antes que el auto que va adelante para aprovechar neumáticos nuevos y ganar tiempo mientras aquel sigue en pista. El [overcut](https://www.formula1.com/en/latest/article/f1-glossary-k-o.6g2hrWHA2pyxbXoe8FT9Db) apuesta a seguir afuera cuando el otro ya paró y sacar ventaja antes de parar más tarde. Ninguno funciona siempre: depende de degradación, calentamiento del nuevo compuesto, tráfico, aire limpio, tiempo perdido en boxes y neutralizaciones. Un [análisis oficial sobre Singapur](https://www.formula1.com/en/latest/article/jolyon-palmers-analysis-singapore-and-the-art-of-undercutting.1NgVyVsZnHTDEA9wi0s5lW) explica por qué esas condiciones cambian la utilidad de cada alternativa.

La lógica trasladable no es "parar = rotar". Es: **un actor debe comprometerse en una ventana corta; la ventaja depende del estado parcialmente oculto del rival y de la reacción que su decisión le provoque**. En VALORANT, por ejemplo, los atacantes pueden invertir temprano habilidades para disputar una zona y forzar una rotación, o mantener opciones abiertas hasta tarde y ejecutar cuando el rival ya comprometió defensores y utilidad. Esta es una comparación de *timing*, opcionalidad, presión y coste de reacción. Una rotación tardía no equivale a un overcut reglamentario; tampoco hay neumático nuevo que devuelva habilidades gastadas en la misma ronda.

**Ejemplo numérico ilustrativo, inventado:** antes de parar, A está a 2,0 s detrás de B. A para antes; su primera vuelta con neumático nuevo le permite recuperar 2,8 s respecto de B, que aún corre con el viejo. Sin tráfico ni diferencia adicional en paradas, A pasaría por delante cuando B pare: margen aproximado 0,8 s. Si A sale detrás de tráfico y pierde 1,4 s, el margen pasa a −0,6 s. La cuenta enseña por qué una decisión observable no permite inferir "el equipo sabía que iba a funcionar"; depende de un estado adicional. Los números no describen una carrera real.

**Ejemplo táctico ilustrativo, inventado:** atacantes muestran presencia y gastan un humo en A a los 25 segundos; defensores rotan dos personas desde B. Hipótesis H1: entrada genuina en A, interrumpida por una defensa fuerte. H2: señuelo planificado para llegar a B. H3: exploración con posibilidad de decidir tarde. H4: error de coordinación. Si la señal se repite con el mismo patrón de movimientos y el Spike termina en B solo después de una rotación rival observable, H2 gana plausibilidad; todavía habría que comparar rondas donde los defensores **no** rotaron. Si los atacantes gastan un recurso caro y llegan tarde a B aun sin rotación, el supuesto señuelo se vuelve menos convincente. Sin estado de visión/sonido, NIVEN no puede afirmar que el defensor "vio el humo y por eso rotó".

## 6. Teoría de la mente sin leer pensamientos

La [planificación inversa de Baker, Saxe y Tenenbaum](https://dspace.mit.edu/entities/publication/2e23673d-f720-4720-98bc-6db894ba27e1) pregunta qué objetivo podría producir una secuencia de acciones bajo un modelo de planificación aproximadamente racional. El [documento ToM de NIVEN](https://github.com/annatchijova/niven/blob/main/docs/investigacion/teoria-de-la-mente.md) propone trasladar esa idea a objetivos de sitio, rutas y creencias rivales. En F1, una parada temprana puede obedecer a "quiero pasar al de adelante", "estoy a punto de perder los neumáticos", "veo tráfico favorable" o "respondo a un safety car". En VALORANT, acercarse a A puede significar ataque, reconocimiento, distracción o posibilidad de pivote.

Una notación útil para ambos: `P(H_i | O, C) ∝ P(O | H_i, C) × P(H_i | C)`, donde `O` son señales **disponibles al observador relevante**, `C` es el contexto y `H_i` es una explicación candidata. La fórmula es una plantilla para comparar hipótesis, no una licencia para inventar probabilidades. Si las verosimilitudes no están calibradas o los datos no permiten distinguir H1 de H2, el resultado debe ser **ABSTAIN: H1 y H2 siguen siendo compatibles**. El valor añadido es indicar qué observación las separaría.

En ambos deportes el "enemigo" también aprende de lo que mostramos. Nivel 0: repetimos una táctica útil. Nivel 1: el rival la anticipa. Nivel 2: hacemos visible la táctica para inducir esa anticipación y luego variamos. Esta escalera es una **hipótesis de estrategia**, no una prueba de que un equipo real pensó en "nivel 2". NIVEN puede medir exposiciones y contrastar respuestas observables; la intención privada requiere testimonio o evidencia adicional.

## 7. Matriz de hipótesis que sí podría orientar un estudio

| Pregunta | Explicaciones rivales | Observación discriminante posible | Límite o abstención |
|---|---|---|---|
| F1: FP2 lento | Potencial bajo; tanda larga con combustible; neumático distinto; programa técnico; ocultación deliberada | Mismas condiciones observables en tandas repetidas; ritmo de carrera y clasificación posteriores; información del equipo sobre programa de pruebas | Una vuelta lenta aislada no identifica intención ni rendimiento máximo. |
| F1: parada temprana | Undercut; degradación inesperada; cubrir rival; responder a neutralización | Huecos y tiempos antes/después, tráfico de salida, estado de neumáticos y radio si se publica | El éxito posterior no prueba cuál motivo dominó la decisión inicial. |
| VAL: sitio cedido pronto | Debilidad; defensa orientada a retomar; ahorro; condicionamiento; ruido | Comparar a igualdad de mapa, lado, composición y economía; ver despliegue de habilidades y resultados de retoma | Si solo hay rondas de bajo presupuesto, debilidad y ahorro pueden ser indistinguibles. |
| VAL: presencia temprana en A, final en B | Entrada abortada; amague; plan flexible; fallo | Hora del compromiso, posición del Spike, gasto de habilidades, respuesta defensiva observable, casos en que nadie rota | Trayectoria completa no revela lo que oyó o creyó cada rival. |
| VAL: ruptura de un patrón | Adaptación; plan reservado; cambio económico; roster/parche; azar | Comparar rupturas predefinidas en rondas de mayor valor con controles por economía, rival y mapa | Concentración estadística no identifica por sí misma intención de engañar. |
| Contrainteligencia: nos leen temprano | Señal legible; composición obligada; sesgo del conjunto; scouting del rival | Comparar la predicción que produciría un observador con información pública **disponible entonces** frente a alternativas | Predecibilidad retrospectiva no equivale a conocimiento del adversario en vivo. |

Un protocolo serio fija **antes** de mirar resultados la unidad de análisis (ronda/mapa/serie), qué cuenta como "ceder", cuándo se considera elegido un sitio, qué constituye "alto valor", qué contextos se emparejan y qué resultado haría abandonar cada hipótesis. Luego separa entrenamiento, validación y muestra final; agrupa por equipo y serie para evitar tratar rondas correlacionadas como experimentos independientes; compara contra baselines simples, y publica tamaños muestrales e intervalos o límites de potencia. Las pruebas exactas son útiles para muestras pequeñas, pero "no rechazar" **no demuestra** mezcla óptima, engaño ausente ni igualdad de estrategias. La [nota metodológica del repo](https://github.com/annatchijova/niven/blob/main/docs/investigacion/teoria-de-la-mente.md) propone pruebas de independencia serial y de reparto de elecciones; en VALORANT sus supuestos requieren controles por lado, mapa, economía, rival, resultado previo y fase de la ronda. Un sitio puede tener tasas de victoria distintas aun si la mezcla estratégica es sensata, por selección de contexto.

### Lo que puede medir la futura herramienta y lo que no

| Salida propuesta | Observación necesaria | Estado hoy |
|---|---|---|
| Ficha de hipótesis: evidencia a favor/en contra, alternativas y ABSTAIN | Eventos normalizados y definiciones explícitas | Diseño conceptual del README. |
| Contexto económico por ronda | Créditos, armas y habilidades reconstruidos confiablemente | El documento de NIVEN reporta que GRID no trae evento de compra explícito: hay que comprobar los deltas. |
| Reconocimiento de objetivo y exposición propia | Posiciones, tiempo, mapa, señales visibles para el adversario | Propuesta; la visibilidad del jugador no sale del registro reportado. |
| Lista de rondas/VOD para revisión humana | Identificadores de partida y correspondencia temporal con vídeo | Propuesta útil si existe esa correspondencia. |
| Afirmar "el rival fingió debilidad" | Evidencia de incentivos, observaciones discriminantes y, idealmente, testimonio | No identificable solo por repetición de un patrón. |

## 8. Qué usaría en la presentación de NIVEN

La F1 funciona como **puerta de entrada para el jurado**; después conviene mostrar rápidamente un caso de VALORANT. La secuencia de cuatro láminas podría ser:

1. **Una observación, cinco causas.** Imagen conceptual de una tanda lenta en FP2: ritmo real, combustible, neumático, prueba, ocultación. La idea es que el cronómetro solo responde *qué pasó*.
2. **El equivalente táctico.** Cinco rondas de defensa pasiva del mismo sitio; superponer economía, posiciones y utilidad, con dos explicaciones todavía compatibles.
3. **La salida de NIVEN.** "H1 y H2 siguen vivas; una ronda full buy ante una entrada comparable ayudaría a distinguirlas"; evidencia, contraevidencia y nivel de observabilidad.
4. **La inversión.** "Si leemos así al rival, ¿qué podrían leer de nosotros?" Mostrar una señal propia temprana y el costo de cambiarla.

Texto breve para la narración en español: **"En F1, una vuelta lenta de prácticas no demuestra que el auto sea lento. En VALORANT, ceder un sitio tampoco demuestra una debilidad. NIVEN compara explicaciones, muestra la evidencia que las separa y avisa cuando todavía no se puede decidir."** En la diapositiva en inglés: **"A slow practice lap does not prove a slow car. An early site concession does not prove a weak defense. NIVEN tests rival explanations—and tells coaches what evidence would distinguish them."**

## 9. Juicio sobre el comentario de Claude

| Afirmación | Evaluación |
|---|---|
| "Dos actores con información asimétrica" | Útil si se refiere a **un enfrentamiento estratégico focal**: en F1 hay muchos autos y escuderías; VALORANT tiene dos equipos y diez jugadores. |
| "Historial público que el rival estudia" | Sí, pero la práctica privada, telemetría interna, VOD público y registro de GRID tienen accesos diferentes. |
| "Sandbagging en FP2 y clasificación" | FP2 y pretemporada son buenos ejemplos. Clasificación: distinguir ahorro de neumáticos/gestión de corte de Q1–Q2 de ocultar rendimiento deliberadamente, especialmente en Q3. |
| "Red Bull corriendo liviano en FP2 para esconder ritmo" | Ejemplo causal invertido y atribución no documentada: menos combustible suele acelerar la vuelta. |
| "Señal cara de verdad o cheap talk" | Buena **pregunta**, pero la señal solo discrimina tipos cuando se prueban destinatario, costos diferenciales y respuestas; pasividad temprana no es necesariamente cheap talk. |
| "Undercut/overcut como BToM" | Buen ejemplo de inferencia bajo estado oculto y reacción estratégica; no es por sí solo BToM ni hay correspondencia literal con una rotación o una ronda de VALORANT. |
| "F1 legible para un jurado" | Buena hipótesis de comunicación. Probarla con alguien ajeno a VALORANT; no afirmar que todo el jurado conoce F1. |

**Conclusión en español.** La analogía funciona donde enseña una disciplina de inferencia: una decisión visible admite varias causas, y el rival puede anticipar que lo observás. Su mayor riesgo es convertir una metáfora comunicativa en prueba de intención. La contribución distintiva de NIVEN sería mantener explícitas las explicaciones rivales, las variables que faltan, el precio de una inferencia errada y el caso honesto de **ABSTAIN**.

---

## Fuentes y estado de la evidencia

- **Materiales primarios del proyecto:** [README de NIVEN](https://github.com/annatchijova/niven/blob/main/README.md); [índice de investigación](https://github.com/annatchijova/niven/blob/main/docs/investigacion/README.md); [mapeo de conceptos](https://github.com/annatchijova/niven/blob/main/docs/investigacion/mapeo-conceptos-investigaciones.md); [teoría de la mente](https://github.com/annatchijova/niven/blob/main/docs/investigacion/teoria-de-la-mente.md); [investigación de dominio y del hackathon](https://github.com/annatchijova/niven/blob/main/docs/investigacion/dominio-hackathon-y-perfilamiento.md). Las notas de investigación contienen propuestas y hechos reportados del conjunto de datos, no evidencia de software ya implementado; sus hallazgos redactados por modelos requieren validación independiente.
- **Fuentes oficiales deportivas/del juego:** [terminología de F1: sandbagging](https://www.formula1.com/en/latest/article/f1-glossary-p-t.GBhLQtpeu9b8LrK5VM0F1), [undercut](https://www.formula1.com/en/latest/article/f1-glossary-u-z.5JSlDsnyvYmbK0TCjTs7KB), [overcut](https://www.formula1.com/en/latest/article/f1-glossary-k-o.6g2hrWHA2pyxbXoe8FT9Db), [Bernie Collins sobre los test de pretemporada](https://www.formula1.com/en/latest/article/essential-guide-how-to-read-bahrain-pre-season-testing-with-f1-strategy.2CkqwrzR0PSA013BRRnOQR.2CkqwrzR0PSA013BRRnOQR), [análisis de estrategia de F1 sobre el undercut](https://www.formula1.com/en/latest/article/jolyon-palmers-analysis-singapore-and-the-art-of-undercutting.1NgVyVsZnHTDEA9wi0s5lW), [informe de clasificación 2026](https://www.formula1.com/en/latest/article/what-the-teams-said-qualifying-in-qatar-2026.4edXRsCozPVWBb7op3mc7S), [guía para principiantes de Riot](https://playvalorant.com/en-gb/news/announcements/beginners-guide/) y [Devpost de Cloud9 × JetBrains](https://cloud9.devpost.com/).
- **Investigación original:** [Spence (1973), *Job Market Signaling*](https://doi.org/10.2307/1882010); [Akerlof (1970), *The Market for "Lemons"*](https://academic.oup.com/qje/article/84/3/488/1896241); [Crawford y Sobel (1982), *Strategic Information Transmission*](https://www.haverford.edu/sites/default/files/CrawfordSobel1982.pdf); [Baker, Saxe y Tenenbaum (2009), *Action Understanding as Inverse Planning*](https://dspace.mit.edu/entities/publication/2e23673d-f720-4720-98bc-6db894ba27e1). Estos marcos se aplican acá **como hipótesis y analogías formales**, no como validación empírica de NIVEN ni de las intenciones de ningún equipo nombrado.
- **Ejemplos inventados:** cada número del ejemplo de undercut de 2,0/2,8/1,4 segundos y cada acción del ejemplo de sitio A-a-B se construyó únicamente para que la lógica fuera verificable. No se analizó ninguna partida real de F1 ni de VALORANT para este informe.
