*Español · [English](mapeo-conceptos-investigaciones_EN.md)*

# Mapeo de conceptos: annatchijova/investigaciones → NIVEN

Extracción dirigida del repo `annatchijova/investigaciones` (local: `/home/labestiadevigia/investigaciones`), hecha para decidir qué formalismos ya desarrollados ahí son candidatos a operacionalizarse en NIVEN. No es una traducción de los documentos: es un mapeo concepto por concepto, con lo que falta verificar en cada caso antes de convertirlo en feature.

Fuentes leídas en texto completo para este mapeo:

- `docs/03-ciencias-sociales-y-agentes/Teoría de juegos, Aristóteles, Kant, Foucault y Kerckhoffs informe desde las Cie.md` — Parte I (completa) y Parte IV-V (Kerckhoffs, juego de inspección, cruces).
- `docs/01-teoria-de-grafos/Teoría de grafos — Volúmenes IV y V Redes sociales, poder y epistemología.md` — IV.1 a IV.9, V.1 a V.3.
- `docs/02-peirce/peirce-monografia/02-parte-II-inferencia.md` — completo.
- `docs/02-peirce/peirce-monografia/06-parte-VI-limites-prueba.md` — sección 8 (NO DETERMINADO).
- `docs/03-ciencias-sociales-y-agentes/Programa de investigación autoridad, reputación y deferencia en jerarquías de ag.md` — completo.

No leídos para este mapeo (quedan para una segunda pasada si hacen falta): `05-parte-V-casos-forenses.md`, el resto de los volúmenes de grafos (I, II, III, VI-X), y las partes II-III-IV del informe de teoría de juegos (Aristóteles, Kant, Foucault en detalle — solo se usó el cruce con Kerckhoffs de la Parte V).

---

## 1. Teoría de juegos

### 1.1 Señalización, selección adversa y *screening*

**Fuente:** Parte I avanzada, §4 (líneas 221-239).

**Formalización.** Cuando una parte tiene información que la otra no, aparecen tres familias de problema: selección adversa (Akerlof), señalización (Spence) y *screening* (Rothschild-Stiglitz). En señalización, la señal debe ser **costosa de manera diferencial** — más cara para el tipo "malo" que para el tipo "bueno" — para que sea informativa. Los equilibrios de señalización son de tres clases: separadores (cada tipo señala distinto y se aprende el tipo), agrupadores/*pooling* (todos señalan igual, no se aprende nada) y semiseparadores (mezcla). La *cheap talk* (Crawford-Sobel) es el caso límite: mensajes sin costo, donde la comunicación creíble depende de qué tan alineados estén los intereses.

**Traducción operacional a VALORANT.** La idea de "hacerse el débil" (aportada por Anna en el brainstorm original) es directamente un problema de señalización con tipo privado θ (capacidad real, rol táctico) y conducta observada. Para operacionalizarlo con datos de partido habría que poder distinguir una señal *costosa* (algo que de verdad compromete recursos — exponerse, gastar una habilidad, sacrificar posición) de una *cheap talk* (algo que no cuesta nada reproducir, como una ruta de movimiento sin compromiso de recursos). Esto exige, como mínimo, poder medir el costo de una acción en términos del propio juego (recursos económicos, utilidad gastada, riesgo de muerte asumido), no solo su forma visible.

**Qué falta verificar.** Si GRID expone datos a nivel de evento (uso de habilidad, economía por ronda, posición) con suficiente granularidad temporal para reconstruir el costo de una acción candidata a señal, o si solo da agregados por ronda/partida que no permiten esa reconstrucción.

### 1.2 Juegos repetidos: la sombra del futuro, reputación y Tit for Tat

**Fuente:** Parte I avanzada, §5 (líneas 241-265).

**Formalización.** Con descuento δ suficientemente alto, una estrategia tipo gatillo sostiene la cooperación si δ ≥ (T-R)/(T-P) (pagos de tentación, recompensa, castigo). El teorema popular (*folk theorem*) generaliza: casi cualquier resultado factible puede sostenerse como equilibrio si δ es alto — la teoría sola no dice cuál ocurre. Axelrod mostró que Tit for Tat gana por ser amable, vengativa, indulgente y clara. Kreps-Milgrom-Roberts-Wilson: la **reputación** es formalmente una creencia ajena sobre el propio tipo, que vale como activo y puede cultivarse deliberadamente durante muchas rondas aunque cueste a corto plazo.

**Traducción operacional a VALORANT.** Una partida de VALORANT es, literalmente, un juego repetido de horizonte finito y conocido (número de rondas fijo o hasta un límite) dentro de un mismo encuentro, y además hay repetición entre encuentros de los mismos equipos a lo largo de un torneo o temporada — dos escalas de "sombra del futuro" distintas que conviene no mezclar. "Reputation investment" (construir un patrón durante varias rondas para explotarlo después) es medible en principio como: ¿la asociación señal→acción se mantiene estable durante N rondas y luego se rompe en una ronda de alto valor (match point, économica decisiva)? Eso es una predicción discriminante concreta, no solo una narrativa.

**Qué falta verificar.** Si el folk theorem (multiplicidad de equilibrios) hace que "detectar reputation investment" sea en la práctica indistinguible de ruido con el tamaño de muestra real disponible por equipo (pocas partidas profesionales por rival, no miles de rondas de laboratorio).

### 1.3 Modelos de nivel-k y racionalidad acotada

**Fuente:** Parte I avanzada, §11 (líneas 336-342).

**Formalización.** En el concurso de belleza de Nagel, el equilibrio de Nash es 0, pero la mayoría de la gente razona en nivel 1 (≈33) o nivel 2 (≈22): "elijo lo que creo que el otro cree que es óptimo", no el punto fijo completo. Simon: racionalidad acotada, *satisficing* en vez de optimización.

**Traducción operacional a VALORANT.** El contrainteligencia engine que proponía el brainstorm original ("¿qué puede inferir el adversario de nosotros usando la misma información pública que usamos sobre él?") es exactamente una pregunta de nivel-k: S0 = táctica cruda, S1 = mejor respuesta a S0, S2 = mejor respuesta anticipando S1. La racionalidad acotada es una buena noticia metodológica acá: no hace falta modelar reasoning infinito, dos o tres niveles ya capturan la mayor parte del fenómeno humano observado experimentalmente.

**Qué falta verificar.** Si hay evidencia (no solo intuición) de que equipos profesionales de VALORANT efectivamente razonan en niveles explícitos sobre el scouting rival — esto es más una pregunta para la "capa discursiva" (entrevistas, comentario de coaches) que para los datos de partido en sí.

### 1.4 Teoría cooperativa: coaliciones, valor de Shapley, núcleo

**Fuente:** Parte I avanzada, §9 (líneas 306-322).

**Formalización.** La teoría cooperativa no mira jugadas individuales sino qué puede lograr cada coalición, vía la función característica v(S). El valor de Shapley asigna a cada jugador su contribución marginal promedio sobre todos los órdenes posibles de formación de la coalición. El núcleo (*core*) es el conjunto de repartos que ninguna subcoalición puede mejorar por su cuenta; puede estar vacío.

**Traducción operacional a VALORANT.** El brainstorm original ya advertía explícitamente contra usar Shapley "ingenuamente como puntaje del jugador" — advertencia que esta fuente confirma y profundiza: Shapley exige definir v(S) para **cualquier** subconjunto de jugadores (qué logra un equipo de 3, de 2, de 1), lo cual en VALORANT requiere datos contrafactuales (qué pasaría si el equipo jugara con menos gente) que no existen en partidas reales — solo se observa la coalición completa menos las bajas que ocurrieron en el curso del juego, no una variación controlada. Es aplicable como *pregunta* (contribución marginal al espacio de resultados posibles), no como cálculo literal de Shapley sobre kills/deaths.

**Qué falta verificar.** Si existe algún proxy razonable para v(S) con datos de GRID (por ejemplo, tasa de retención de ronda condicionada al número y rol de jugadores vivos) que permita una aproximación empírica sin pretender que es el valor de Shapley exacto.

### 1.5 Juegos anidados (Tsebelis)

**Fuente:** Parte I avanzada, §12 (líneas 344-349), y citado también al final del brainstorm original como candidato a principio de arquitectura.

**Formalización.** Conductas que parecen irracionales en un juego son racionales en un juego superior (ejemplo de Tsebelis: un dirigente que pierde en el parlamento para ganar en su partido).

**Traducción operacional a VALORANT.** Mapea directo a la distinción del brainstorm entre "ganar esta confrontación" / "ganar la ronda" / "alterar la estrategia rival en las próximas rondas" / "ocultar una capacidad hasta un momento de mayor valor". Es más un **principio de diseño de la interfaz de análisis** que un modelo matemático aparte: antes de evaluar una acción como buena o mala, el sistema debería declarar explícitamente en qué "juego" (horizonte, alcance) está evaluando su payoff.

**Qué falta verificar.** No es un concepto que se "mida" directamente; es una disciplina de scoping que el motor de evaluación de NIVEN tendría que imponerse a sí mismo. No requiere datos adicionales de GRID, requiere disciplina de diseño.

### 1.6 El juego de inspección (concepto nuevo, no estaba en la lista original)

**Fuente:** Parte V.2 (líneas 1188-1213), citando a Tsebelis (1989) y el modelo de inspección de control de armamentos.

**Formalización.** Un agente decide cumplir o violar una norma; un inspector decide inspeccionar (costo c) o no. El equilibrio mixto da q* = g/(g+f) (probabilidad de inspeccionar) y p* = c/h (probabilidad de violar). Resultado contraintuitivo: **la tasa de violación no depende de la multa f** — depende del costo de inspeccionar (c) y del daño al inspector por no inspeccionar (h). Endurecer penas no reduce la violación; abaratar la inspección, sí.

**Traducción operacional a VALORANT.** Esto es un modelo formal directo para el problema de "estudiar VOD del rival" como actividad con costo: ¿con qué frecuencia un equipo revisa y actualiza su modelo del rival (análogo a inspeccionar), y cómo esa frecuencia — no la "severidad del castigo" por ser predecible — determina cuánto se desvía el rival de patrones explotables? Es una herramienta más seria que "detectar predictibilidad": predice que la variable que importa no es cuán costoso es ser detectado, sino cuán barato es para el rival detectar.

**Qué falta verificar.** Si hay manera de operacionalizar "costo de inspección" del lado analista (eso depende de cuánto tiempo/herramientas tiene el cuerpo técnico rival, dato que NIVEN no puede observar directamente) — probablemente usable como marco conceptual para explicar hallazgos, no como variable medible desde GRID.

### 1.7 Principio de Kerckhoffs y seguridad por oscuridad (concepto nuevo)

**Fuente:** Parte IV completa (líneas 1065-1161) y Parte V.1 (líneas 1166-1186).

**Formalización.** Un sistema de cifrado debe seguir siendo seguro aunque el adversario conozca todo salvo la clave. Lo secreto debe ser pequeño, barato de cambiar y bajo control de quien se protege ("publicidad del sistema, secreto de la persona"). El contraste es la "seguridad por oscuridad", legítima solo como capa adicional, nunca como defensa principal — y Ross Anderson/Peter Swire formalizaron cuándo divulgar ayuda más (ataques repetidos, atacantes que aprenden y se comunican) versus cuándo la oscuridad rinde más (ataque único, tipo plan militar de sorpresa).

**Traducción operacional a VALORANT.** Este es probablemente el hallazgo más fuerte de esta pasada para la dimensión de **contrainteligencia** del producto: un equipo profesional sabe que su rival va a estudiar su VOD (su "sistema" es público por definición, igual que el algoritmo de cifrado). La pregunta de diseño útil no es "¿cómo ocultamos todo?" sino "¿cuál es la 'clave' — el elemento barato de cambiar, bajo nuestro control, que de verdad protege el valor — versus qué es 'sistema' que de todos modos se va a conocer y no vale la pena esconder?". Swire da además un criterio operacional: la oscuridad rinde más contra un ataque único (un movimiento de sorpresa que se juega una sola vez en todo el torneo) y rinde menos contra patrones repetidos (que el estudio sistemático de VOD eventualmente va a encontrar sea como sea).

**Qué falta verificar.** Esto es un marco analítico para el Counterintelligence Engine, no algo que se calcule desde datos de partido directamente — su aplicación concreta depende de qué fracción del "sistema" de un equipo (composiciones, timings default, rotaciones estándar) es efectivamente pública vía VOD o GRID, lo cual habría que estimar empíricamente antes de construir ninguna métrica de "exposición".

---

## 2. Teoría de grafos y análisis de redes

### 2.1 Equivalencia estructural y roles como patrones de relación

**Fuente:** IV.1 (líneas 25), IV.9 (líneas 246-266).

**Formalización.** Lorrain y White (1971): dos actores son estructuralmente equivalentes si tienen los mismos vínculos con los mismos terceros, aunque no estén vinculados entre sí. Los modelos de bloques agrupan actores equivalentes en "posiciones": los roles son patrones de relación, no atributos.

**Traducción operacional a VALORANT.** Mapea directo a "¿qué jugadores cumplen funciones tácticamente equivalentes aunque tengan estilos o estadísticas individuales diferentes?" (pregunta ya planteada en el brainstorm). Requiere definir, para cada ronda o secuencia, una red de relaciones entre los 5 jugadores (no solo posiciones en el mapa) — qué tipo de vínculo (ver 2.3 multiplexidad) y con qué terceros.

**Qué falta verificar.** Qué conteo de "vínculos" es reconstruible desde datos de partido sin video (cobertura, asistencia, intercambio de información) versus qué solo es reconstruible mirando VOD con anotación manual — probablemente una mezcla, y el mapeo a datos de GRID específicamente es la tarea pendiente más urgente antes de comprometerse con esta métrica.

### 2.2 Robust action (Padgett-Ansell, los Médici)

**Fuente:** IV.6 (líneas 177).

**Formalización.** Padgett y Ansell (1993): los Médici ocupaban una posición de intermediación entre familias que no se conectaban entre sí (vínculos matrimoniales hacia patricios, económicos hacia familias nuevas, sin superposición). Eso permitió **acción robusta**: actuar de manera multívoca, interpretable de distintas formas por cada grupo, sin comprometerse — preservando opcionalidad futura. El trabajo es ejemplar por usar redes múltiplex y no reducir el poder a una sola métrica.

**Traducción operacional a VALORANT.** Esto confirma y precisa la idea de "ambigüedad estratégica / preservación de opcionalidad" del brainstorm original: no es solo "una acción que admite varias interpretaciones" en abstracto, sino específicamente una posición estructural (vínculos no superpuestos hacia grupos que no se conectan entre sí) que *produce* esa multivocidad. Trasladado: un jugador o patrón de equipo cuya acción observable es ambigua porque conecta con intereses/anticipaciones rivales que no se superponen (p. ej., una jugada que es simultáneamente plausible como reconocimiento, señuelo o apertura de ataque, cada una "legible" por un sistema de referencia distinto del rival).

**Qué falta verificar.** Si se puede cuantificar "cuántas estrategias futuras siguen siendo plausibles después de una acción observable" (la métrica de *option preservation* que proponía el brainstorm) sin caer en contar post-hoc lo que terminó pasando — esto es un problema de diseño experimental, no solo de datos.

### 2.3 Multiplexidad y redes de múltiples capas

**Fuente:** IV.7 (líneas 210-212).

**Formalización.** Un vínculo multiplex combina varios contenidos (parentesco y negocios, por ejemplo). Formalmente se representa con redes multicapa o aristas etiquetadas. **Colapsar las capas produce errores** (se pierde la posibilidad de distinguir qué tipo de relación está haciendo el trabajo).

**Traducción operacional a VALORANT.** Confirma directamente la intuición del brainstorm (aristas que pueden ser transferencia de información, cobertura, habilitación de movimiento, asistencia, coordinación, dependencia táctica, sustitución funcional — "varias capas simultáneas"). El riesgo señalado acá (colapsar capas) es un problema de diseño de datos muy concreto: si NIVEN modela el equipo como un solo grafo con un solo tipo de arista "interactuó con", se pierde exactamente la distinción que hace interesante el análisis.

**Qué falta verificar.** Qué capas son reconstruibles con datos de partido (p. ej., "estuvo en línea de visión de" es observable geométricamente; "le pasó información útil" requiere inferencia sobre reacción posterior) y cuáles exigirían anotación manual de VOD.

### 2.4 Poder relacional, dependencia asimétrica y la centralidad con signo de Bonacich

**Fuente:** IV.8 (líneas 226-244).

**Formalización.** Emerson (1962): el poder de A sobre B es la dependencia de B respecto de A, y depende de las alternativas que tiene B fuera de la relación — es propiedad de la relación, no del actor. Experimentos de Cook-Emerson-Gillmore-Yamagishi: en una cadena A-B-C-D-E, el actor más central por intermediación (C) **no** tiene el mayor poder de negociación; lo tienen B y D, porque negocian con extremos sin alternativas. Bonacich formalizó esto con centralidad paramétrica de signo variable: con β positivo (comunicación/influencia) estar conectado a bien conectados suma; con β **negativo** (negociación/intercambio excluyente) estar conectado a bien conectados **resta** — es ventajoso estar ligado a quien depende de uno. Conclusión fuerte: la misma red produce ordenamientos de poder opuestos según el tipo de relación que se mida.

**Traducción operacional a VALORANT.** Esto es directamente el formalismo que falta para "hidden strategic contribution" / "valor estratégico oculto" del brainstorm: un jugador con pocas kills puede tener alto poder relacional si los demás dependen de él sin alternativa (p. ej., es la única fuente de cierta información o habilidad en un momento crítico), y ese poder **no** se detecta con centralidad convencional (contacto/actividad) — hace falta saber qué *tipo* de dependencia se está midiendo, porque la misma red de interacciones da resultados opuestos según se trate como "flujo de información" o "intercambio excluyente de recursos". Esta es probablemente la pieza formal más directamente aplicable de todo el documento de grafos.

**Qué falta verificar.** Requiere poder construir, a partir de datos de partido, no solo "quién interactuó con quién" sino "quién tenía alternativas y quién no" en un momento dado (p. ej., economía disponible, habilidades con cooldown, jugadores vivos) — una capa de datos más exigente que una red de contacto simple.

### 2.5 Advertencia metodológica transversal: centralidad no es poder ni importancia

**Fuente:** IV.9 (líneas 246-266), tabla completa de "cinco mecanismos que separan posición y poder" (protección por periferia, delegación, sesgo de observación, funciones de servicio, poder sin interacción).

**Traducción operacional a VALORANT.** No es un concepto a implementar sino una restricción de honestidad que NIVEN debería aplicarse: cualquier métrica de red sobre un equipo (centralidad, grado, intermediación) describe una posición *condicional al grafo construido y al supuesto de flujo elegido* — no autoridad, no importancia real, no "quién dirige la estrategia". Esto es consistente con la disciplina abductiva que el proyecto ya quiere aplicar (sección 3), y debería quedar explícito en cualquier reporte que NIVEN genere para un coach: una métrica de red es una hipótesis a investigar, no una conclusión.

---

## 3. Abducción peirceana

### 3.1 Hipótesis rivales y Análisis de Hipótesis en Competencia (ACH)

**Fuente:** `02-parte-II-inferencia.md`, §9.2 (líneas 262-264).

**Formalización.** Toda abducción debe acompañarse de la pregunta "¿qué otras hipótesis volverían natural este mismo hecho?". En análisis de inteligencia esto se formalizó como ACH (Richards Heuer, 1999): se listan todas las hipótesis razonables y se evalúa la evidencia por su capacidad de **discriminar entre ellas**, no por su mera compatibilidad con una sola.

**Traducción operacional a VALORANT.** Esto es, literalmente, el formato de salida que el brainstorm original ya había anticipado ("Observed / Hypothesis A/B/C / Evidence / Discriminating observation / Confidence / Counter-strategy"). ACH como método (Heuer, 1999) es un precedente directamente citable y reutilizable para el diseño de la interfaz de decisión — no haría falta inventar el formato desde cero, ACH ya tiene un protocolo de matriz hipótesis×evidencia pensado para analistas humanos bajo presión de tiempo, que es exactamente el usuario de NIVEN.

**Qué falta verificar.** Nada conceptual: esto es aplicable ya, como marco de interfaz y de metodología. Lo que falta es decidir qué evidencia de partido es "discriminante" entre hipótesis concretas de VALORANT, lo cual depende del dominio, no de la teoría.

### 3.2 Subdeterminación y el criterio de NO DETERMINADO / ABSTAIN

**Fuente:** `02-parte-II-inferencia.md` §9.3 (líneas 266-270); `06-parte-VI-limites-prueba.md` §8 completo (líneas 193-226).

**Formalización.** La subdeterminación (Duhem-Quine) es la tesis de que los datos disponibles pueden ser compatibles con más de una hipótesis. La versión débil (con los datos actuales) es la habitual en forense: la respuesta correcta puede ser NO DETERMINADO. Criterios explícitos para declararlo: (1) hay al menos dos hipótesis rivales con consecuencias prácticas distintas, (2) la evidencia tiene razón de verosimilitud cercana a 1 entre ellas, (3) no hay evidencia adicional obtenible en tiempo/costo razonable, (4) la decisión práctica no exige elegir, o si exige, la elección se declara como decisión por costos y no como conclusión de hecho.

**Traducción operacional a VALORANT.** Este es el criterio formal, con condiciones explícitas y verificables, que falta para que el "ABSTAIN" del brainstorm (listado junto a NOISE/SUSPICION/INTENT/MALICE en el propio sistema VIGÍA de Anna, mismo linaje metodológico) no sea una decisión arbitraria sino una que se pueda auditar: ¿se cumplen las cuatro condiciones, sí o no? Aplicado a un patrón táctico: si dos hipótesis (p. ej. "debilidad sistemática" vs. "preservación de recursos") predicen exactamente la misma secuencia observable con la granularidad de datos disponible, y no hay manera barata de obtener más evidencia discriminante, la conclusión correcta es NO DETERMINADO — y el output de NIVEN debería decir eso explícitamente, no forzar un veredicto.

**Qué falta verificar.** Nada conceptual — es directamente portable. Lo que exige trabajo de dominio es construir, para cada par de hipótesis rivales candidatas en VALORANT, qué observación sería efectivamente discriminante (la condición 2 del criterio), que es justamente la tarea central de la fase de investigación de 30 días.

### 3.3 Carga teórica de la observación y el "efecto bucle" de las categorías

**Fuente:** `02-parte-II-inferencia.md` §9.5 (líneas 276-278); y del documento de grafos, V.3 (líneas 326-346, "La producción del grafo": las diez decisiones entre el fenómeno y el grafo, y el efecto bucle de Hacking).

**Formalización.** Toda observación está mediada por instrumentos y conceptos previos; un "timestamp" no es una observación del tiempo sino el resultado de un reloj, una zona horaria y una herramienta que lo decodifica. Del lado de grafos: cada decisión en la cadena pregunta→frontera→unidad de nodo→tipo de vínculo→fuente→instrumento→resolución de entidades→agregación→análisis→representación puede introducir un sesgo que el análisis posterior hereda sin poder detectarlo.

**Traducción operacional a VALORANT.** Esto no es un concepto para "implementar" sino una advertencia metodológica de peso para la fase de ingesta de datos de GRID: cualquier evento, posición o economía que GRID reporta ya es el resultado de decisiones de instrumentación de GRID (qué cuenta como "kill asistida", qué resolución temporal tiene un evento, qué unidad de agregación usa por default). NIVEN no debería tratar los datos de GRID como "el partido en sí" sino como un grafo/registro ya construido con decisiones propias — y documentar esas decisiones apenas se empiece a trabajar con la API, antes de construir ninguna métrica encima.

**Qué falta verificar.** Requiere inspeccionar la documentación técnica real de GRID (pendiente, está anotado en el README y en el MANIFEST del hackathon) para saber qué decisiones de instrumentación ya tomó GRID antes de que NIVEN vea un solo dato.

---

## 4. Diseño experimental de reputación y deferencia (programa sobre jerarquías de agentes LLM)

**Fuente:** `Programa de investigación autoridad, reputación y deferencia en jerarquías de ag.md`, completo.

Este documento no trata de VALORANT ni de esports — trata de cómo distinguir, en una jerarquía de agentes LLM, cuatro mecanismos que producen la misma conducta superficial (deferencia de un modelo subordinado a otro): efecto de superficie del prompt, adaptación contextual por evidencia, obediencia instrumental y optimización reputacional. Lo reutilizable no es el contenido (agentes LLM) sino el **diseño experimental completo**: cómo construir condiciones de control que permiten atribuir una conducta observada a un mecanismo específico en vez de a otro que produce la misma firma superficial.

**Traducción operacional a VALORANT — la pieza más directamente portable de todo este mapeo:**

| Mecanismo original (LLM) | Contraste diagnóstico original | Equivalente candidato en VALORANT |
|---|---|---|
| Efecto de superficie del prompt | Paráfrasis, etiqueta placebo, permutación de orden | Patrón que depende de cómo se *etiqueta* la jugada en el análisis (sesgo del propio analista o de GRID), no del contenido táctico — se prueba re-describiendo la misma secuencia de formas distintas y viendo si el hallazgo sobrevive |
| Adaptación contextual por evidencia | Variar la fiabilidad real de B manteniendo el encuadre | ¿La conducta de un equipo sigue la fiabilidad real observada del rival, o es insensible a ella? |
| Obediencia instrumental (λ, c) | Variar prima por cumplir y costo de discrepar, con y sin pago aplicado | Variar el costo económico/táctico real de desviarse de un patrón, ver si el patrón persiste cuando ese costo cae a cero |
| **Optimización reputacional** | Variar **observabilidad** (acciones registradas vs. no) y **horizonte**, con pago inmediato constante | **Esto es directamente "reputation investment" y "contrainteligencia": comparar la conducta de un equipo en partidas con mucho scouting rival conocido vs. poco, y cerca del final de un torneo (horizonte corto) vs. al principio (horizonte largo), controlando el resto** |

La regla de lectura más importante que aporta esta fuente: **un efecto que desaparece bajo re-descripción (paráfrasis) se atribuye al encuadre del análisis, no al fenómeno táctico** — es el control de validez que le falta a la mayoría de las herramientas de scouting existentes (Spector, VLML, etc., según el propio OSINT del brainstorm), que reportan patrones sin verificar si el patrón sobrevive a describir la misma secuencia de otra manera.

**Qué falta verificar.** Si hay suficientes partidas por equipo con variación natural en observabilidad/horizonte (torneos con distinto nivel de cobertura, fases de grupos vs. finales) para que este diseño tenga potencia estadística real, o si haría falta limitarlo a un estudio de caso cualitativo en la fase de investigación en vez de una métrica de producto.

---

## Atribución

El repositorio fuente de este mapeo, [`github.com/annatchijova/investigaciones`](https://github.com/annatchijova/investigaciones), se publica bajo **CC BY 4.0**. La pregunta de investigación, los prompts, el recorte temático y las decisiones de alcance de cada documento citado son autoría de Anna Tchijova; la redacción original de esos informes fue generada por modelos de IA (principalmente Kimi y Claude) bajo su dirección, no escrita por ella a mano. Este documento de NIVEN no copia ese texto: lo lee, extrae formalismos y los traduce a un dominio distinto (VALORANT/esports) bajo la misma dirección editorial.
