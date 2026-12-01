*Español · [English](teoria-de-la-mente_EN.md)*

# Teoría de la mente para inteligencia y contrainteligencia competitiva

**Proyecto:** NIVEN — investigación de dominio, fase de concepto
**Documento:** 01 de 02
**Fecha:** 2026-11-30
**Autoría:** pregunta, alcance y decisiones de Anna Tchijova; redacción de Claude (Anthropic). Mismo régimen que el repositorio `investigaciones`.

---

## 0. Estatus epistémico y leyenda

Cada afirmación relevante lleva una etiqueta doble.

| Etiqueta | Significado |
|---|---|
| **A** | Confianza alta: está en la fuente primaria citada y fue verificada en esta sesión. |
| **M** | Confianza media: fuente secundaria, o fuente primaria leída solo en su resumen. |
| **B** | Confianza baja: conjetura que hay que medir antes de usar. |
| **D** | Documentado: lo dice la fuente. |
| **I** | Inferencia propia de este informe: es la aplicación a NIVEN, no algo que la fuente afirme. |

Regla de lectura: todo lo que dice "para NIVEN" es **I** salvo que se indique otra cosa. Ninguna de estas inferencias fue medida todavía contra datos GRID.

---

## 1. Pregunta de investigación

El README de NIVEN plantea la pregunta central así: ante un patrón observado en un rival, ¿qué explicaciones compiten (debilidad real, ahorro de recursos, condicionamiento deliberado, ruido) y cuáles no se pueden distinguir con la evidencia disponible? Plantea también la pregunta inversa: qué puede inferir un rival sobre nosotros a partir de datos públicos.

Formulado en términos de teoría de la mente (ToM), las dos preguntas son:

1. **Inteligencia (ToM de primer orden).** A partir de conducta observable, inferir estados latentes del rival: objetivo de la ronda, creencias sobre nuestra posición, restricciones de recursos, plan.
2. **Contrainteligencia (ToM de segundo orden).** Modelar qué cree el rival sobre nosotros, y cuánto de nuestra intención revela nuestra conducta antes de que la ejecutemos.

El informe recorre los marcos formales que existen para cada pregunta, qué aporta cada uno y dónde se rompe. Al final hay un inventario de componentes derivados y un conjunto de hipótesis falsables.

---

## 2. Definición operativa

ToM es la capacidad de representar estados mentales ajenos (deseos, creencias, intenciones) para explicar y predecir conducta. El término viene de Premack y Woodruff (1978) [A, D; citado como origen en Rabinowitz et al. 2018 y en Strachan et al. 2024].

Para NIVEN conviene una definición más estrecha y computable [I]:

> Dado un modelo generativo de cómo un agente elige acciones a partir de estados latentes (objetivo, creencia, recurso), la ToM es la inversión de ese modelo: la distribución posterior sobre los estados latentes, condicionada a las acciones observadas.

Esta definición tiene una consecuencia de diseño. La ToM queda separada en dos piezas auditables: el **modelo directo** (cómo actúa un equipo que quiere X) y el **procedimiento de inversión**. Las dos pueden ser determinísticas. Ninguna requiere un LLM.

---

## 3. Mapa de marcos

| # | Marco | Pregunta que responde | Pieza de NIVEN |
|---|---|---|---|
| 3.1 | ToM bayesiana / planificación inversa | ¿Qué objetivo explica esta trayectoria? | Motor de inteligencia |
| 3.2 | Aprendizaje por refuerzo inverso (IRL) | ¿Qué preferencias explican esta política? | Justificación formal de ABSTAIN |
| 3.3 | Reconocimiento de planes y objetivos | ¿A qué sitio va, y desde cuándo se nota? | Inteligencia y contrainteligencia |
| 3.4 | Nivel-k / jerarquía cognitiva | ¿Cuántos pasos de razonamiento hace el rival? | Profundidad máxima del modelo |
| 3.5 | I-POMDP | ¿Cómo se representan creencias anidadas? | Formalismo de referencia |
| 3.6 | ToM de orden superior en agentes | ¿Cuándo conviene modelar más profundo? | Calibración de profundidad |
| 3.7 | Modelado de oponentes (revisión) | ¿Qué métodos existen y qué supuestos traen? | Catálogo de métodos |
| 3.8 | Explotación segura | ¿Cuánto explotar sin quedar expuesto? | Salida de recomendación |
| 3.9 | Enseñanza estratégica | ¿El rival nos está condicionando? | Hipótesis de condicionamiento |
| 3.10 | Engaño en planificación de rutas | ¿Cómo se mide la capacidad de engañar? | Contrainteligencia |
| 3.11 | Legibilidad y predictibilidad | ¿Cuán legible es nuestra intención? | Contrainteligencia |
| 3.12 | Control reflexivo | ¿Cómo se induce una decisión ajena? | Marco conceptual de condicionamiento |
| 3.13 | Minimax en datos naturales | ¿Un rival mezcla bien o es explotable? | Prueba estadística determinística |
| 3.14 | Modelos mentales compartidos | ¿El equipo actúa como un agente o como cinco? | Unidad de análisis |
| 3.15 | Hanabi y ToM cooperativa | ¿Cómo se infiere intención dentro del propio equipo? | Comunicación implícita |
| 3.16 | ToM aprendida (ToMnet) | ¿Se puede aprender ToM de los datos? | Alternativa descartada por volumen |
| 3.17 | ToM en LLMs | ¿Puede un LLM hacer la inferencia? | Límite del rol del LLM |

---

### 3.1 ToM bayesiana y planificación inversa

**Qué dice [A, D].** Baker, Saxe y Tenenbaum formalizan la comprensión de la acción como *planificación inversa*. El observador supone que el agente planifica de forma aproximadamente racional y recupera sus objetivos invirtiendo ese modelo con inferencia bayesiana: combina la verosimilitud de las acciones con un prior sobre estados mentales (Baker, Saxe y Tenenbaum 2009, *Cognition* 113(3):329–349). En los experimentos usaron agentes animados que se movían en laberintos simples y compararon modelos con distintos priors de objetivo contra los juicios humanos. El modelo BToM posterior (Baker et al. 2017, *Nature Human Behaviour*) infiere a la vez creencias, deseos y percepciones, y lo hace a partir de cómo se mueve un agente en su entorno espacial local y de lo que puede ver.

**Por qué importa para NIVEN [I].** VALORANT es exactamente ese escenario: agentes que se mueven en un mapa con línea de visión limitada. Lo que ve un jugador condiciona lo que cree, y lo que cree condiciona hacia dónde va. BToM es el marco más cercano a la pregunta de NIVEN, y además es generativo: produce hipótesis con verosimilitud, no etiquetas.

**Límite [I].** BToM supone un modelo directo razonable de "cómo actuaría un equipo que quiere ir a B". En VALORANT ese modelo es costoso de construir (rutas, tiempos, utilidad). Una versión mínima viable puede usar costos de ruta sobre un grafo de zonas del mapa, en lugar de física continua.

### 3.2 Aprendizaje por refuerzo inverso: la ambigüedad es estructural

**Qué dice [A, D].** Ng y Russell (2000) plantean IRL como el problema de extraer una función de recompensa a partir de conducta óptima observada. Muestran que el conjunto de soluciones contiene muchas soluciones degeneradas, entre ellas la recompensa idénticamente cero. Skalse y Abate (2024) lo generalizan: suele haber múltiples funciones de recompensa compatibles con una política, así que la recompensa es solo *parcialmente identificable* y el problema tiene una ambigüedad fundamental. Además, para inferir la recompensa hace falta un modelo de conducta, que puede estar mal especificado.

**Por qué importa para NIVEN [I].** Este es el fundamento formal de ABSTAIN. "Debilidad real" y "ahorro de recursos" son dos hipótesis de preferencias distintas que pueden generar exactamente la misma conducta observable. Cuando eso pasa, la respuesta correcta no es elegir la más probable con un umbral arbitrario, sino declarar que el conjunto de hipótesis compatibles tiene más de un elemento. ABSTAIN deja de ser una salida defensiva y pasa a ser el reporte honesto de la clase de equivalencia observacional.

**Consecuencia de diseño [I].** El motor debería emitir, junto con cada veredicto, la *partición* de hipótesis: cuáles quedan refutadas, cuáles sobreviven y si las sobrevivientes son distinguibles con datos adicionales (y con cuáles). Esto convierte el ABSTAIN en algo accionable: "no se puede distinguir A de B con estos datos; se distinguiría observando C".

### 3.3 Reconocimiento de planes y de objetivos

**Qué dice [A, D].** Ramírez y Geffner (AAAI 2010) resuelven el reconocimiento probabilístico de planes sin biblioteca de planes, usando planificadores clásicos. La probabilidad de una ejecución parcial dada una meta se define por la *diferencia de costo* entre alcanzar la meta cumpliendo las observaciones y alcanzarla sin cumplirlas. Con eso obtienen una distribución posterior sobre metas. El supuesto es que las acciones tienen efectos determinísticos y que agente y observador conocen el estado inicial.

**Por qué importa para NIVEN [I].** Ofrece una implementación sencilla y auditable de BToM para rutas. En un grafo del mapa con costos de traslado, la diferencia de costo entre "ir a A pasando por donde pasó" y "ir a A por el camino óptimo" mide cuánto apoya la trayectoria observada a la hipótesis A. Es aritmética de caminos mínimos: se puede calcular en `Fraction` si los costos son racionales.

**Límite [I].** El supuesto de información completa sobre el estado inicial no se cumple en VALORANT, porque cada equipo ignora la posición del otro. Para inteligencia (nosotros observando la grabación del rival) el problema se atenúa, porque la grabación muestra el estado completo. Para modelar qué *creía* el rival en cada momento, en cambio, hace falta reconstruir su visibilidad.

### 3.4 Nivel-k y jerarquía cognitiva

**Qué dice [A, D].** En la jerarquía cognitiva (Camerer, Ho y Chong, *QJE* 2004) los jugadores de paso 0 eligen al azar y los de paso k responden óptimamente suponiendo que los demás se distribuyen entre los pasos 0 y k−1. Según los autores, el modelo ajusta datos experimentales y explica por qué el equilibrio predice bien en unos juegos y mal en otros. Un promedio de 1,5 pasos ajusta datos de muchos juegos. Los modelos nivel-k provienen de Stahl y Wilson (1994–95) y de Nagel (1995) [M, D; vía Crawford].

**Advertencia de la propia literatura [A, D].** Georganas, Healy y Weber encuentran que el nivel de razonamiento de un sujeto no es estable entre familias de juegos. Concluyen que el modelo nivel-k es una heurística más, que se activa en algunos contextos estratégicos y en otros no.

**Por qué importa para NIVEN [I].** Da una escala explícita para la profundidad del modelo. "El rival se adapta a lo que hicimos la ronda anterior" es nivel 1. "El rival anticipa que vamos a esperar su adaptación" es nivel 2. La advertencia de Georganas et al. implica que el nivel no debe asignarse como atributo fijo de un equipo, sino estimarse por contexto (mapa, lado, situación económica) y con incertidumbre explícita.

### 3.5 I-POMDP: creencias anidadas

**Qué dice [A, D].** Gmytrasiewicz y Doshi (*JAIR* 24, 2005) extienden los POMDP a entornos multiagente incluyendo modelos de otros agentes en el espacio de estados. Las creencias pueden incluir creencias sobre las creencias de otros, anidadas hasta niveles arbitrarios; los autores las llaman *creencias interactivas*. Como las creencias pueden anidarse infinitamente, en general solo se pueden calcular actualizaciones aproximadas. Los propios autores presentan el marco como complemento del enfoque de equilibrio de Nash, que puede no tener solución única.

**Por qué importa para NIVEN [I].** Es el formalismo de referencia para escribir el problema con precisión, no para resolverlo en un hackathon. Sirve para la documentación: deja claro qué está aproximando NIVEN y qué está ignorando. Un I-POMDP truncado al nivel 1 o 2, con un espacio de estados discreto y chico, es una especificación honesta del motor.

### 3.6 ToM de orden superior: cuándo conviene ir más profundo

**Qué dice [A, D].** De Weerd, Verbrugge y Verheij estudian en simulación agentes con ToM de distintos órdenes en el juego de negociación *Colored Trails*. En competencia, los agentes de primer y segundo orden negocian mejor que los de orden inferior, pero no encuentran ventaja adicional en órdenes más altos (*JAAMAS* 2017). En un trabajo posterior muestran que el beneficio de la ToM de orden superior depende mucho de la predictibilidad del entorno: si el entorno es muy predecible, la ToM aporta poco (*JAAMAS* 2022).

**Por qué importa para NIVEN [I].** Hay dos consecuencias:

- **Techo de profundidad.** No hay evidencia que justifique modelar más allá del segundo orden. NIVEN puede fijar ese techo como decisión de diseño documentada, en lugar de presentarlo como limitación.
- **Cuándo vale la pena la ToM.** El valor de modelar intenciones crece con la imprevisibilidad. Un rival muy predecible se explota con estadística de frecuencias, sin ToM. La ToM rinde con rivales que varían. NIVEN podría medir primero la predictibilidad del rival (entropía de sus elecciones por contexto) y decidir a partir de eso qué nivel de modelo aplicar.

### 3.7 Modelado de oponentes: catálogo y problemas abiertos

**Qué dice [A, D].** Albrecht y Stone (*Artificial Intelligence* 258, 2018) revisan los métodos para que un agente modele a otros. Entre las familias que cubren están la reconstrucción de políticas, los modelos gráficos, el modelado de grupos, el modelado implícito, la prueba de hipótesis sobre modelos de agentes y el uso seguro de modelos. Entre los problemas abiertos que listan figuran la reconstrucción de políticas bajo observabilidad parcial, la exploración segura, el modelado de conductas que cambian y la revisión autónoma de modelos.

**Por qué importa para NIVEN [I].** Dos secciones encajan con NIVEN casi sin adaptación:

- *Prueba de hipótesis para modelos de agentes*: es el núcleo peirceano de NIVEN escrito en el vocabulario de la IA multiagente.
- *Modelado de conductas que cambian*: los equipos cambian de jugadores, de parche y de grupo de mapas. Un perfil sin fecha de vencimiento es un error de diseño. Cada hipótesis debería llevar la ventana temporal y el parche de los datos que la sostienen.

### 3.8 Explotación segura

**Qué dice [A, D].** Ganzfried y Sandholm (EC 2012; *ACM TEAC* 2015) estudian estrategias que explotan las debilidades de un rival sin perder la garantía del valor del juego, usando un margen de seguridad que se va acumulando según el historial de la partida. La literatura posterior llama a este riesgo el problema de "ser enseñado y explotado": el rival aparenta una debilidad, uno se desvía para explotarla, y queda expuesto. Ganzfried (2022) define además el equilibrio ε-seguro.

**Por qué importa para NIVEN [I].** Es el puente entre el diagnóstico y la recomendación. Si NIVEN detecta un patrón explotable, la pregunta siguiente es cuánto desviarse del plan base para explotarlo. La explotación segura da una regla: desviarse en proporción a la evidencia acumulada y nunca más allá de lo que se puede perder sin bajar del valor base. Para un hackathon basta con el concepto en forma cualitativa: cada recomendación de explotación lleva un "costo si el patrón era cebo".

### 3.9 Enseñanza estratégica: la hipótesis de condicionamiento

**Qué dice [A, D].** Camerer, Ho y Chong (*Journal of Economic Theory* 104, 2002) extienden su modelo de aprendizaje EWA a una mezcla de jugadores adaptativos y sofisticados. Un jugador sofisticado y previsor puede elegir conductas que "enseñan" al adaptativo, y así construir una reputación. Los autores lo presentan como una explicación de la formación de reputación basada en el aprendizaje, alternativa a la estándar basada en tipos.

**Por qué importa para NIVEN [I].** Es la formalización académica de la hipótesis de "condicionamiento deliberado" del README. Distingue dos tipos de rival:

- **Adaptativo:** responde a lo que le pasó. Su patrón cambia después de perder.
- **Sofisticado previsor:** sostiene un patrón para que lo aprendamos y lo rompe cuando más le conviene.

La firma observable del segundo [B, hay que medirlo]: un patrón estable en rondas de poco valor y rupturas concentradas en rondas de mucho valor (pistolas, puntos de partido, la ronda posterior a una pausa táctica, el primer full buy después de un eco). Esto se puede probar: si las rupturas de patrón se distribuyen uniformemente entre rondas, la hipótesis de condicionamiento no tiene apoyo. Si se concentran en las rondas de mayor valor, lo tiene.

### 3.10 Engaño en la planificación de rutas

**Qué dice [A, D].** Masters y Sardiña (IJCAI 2017) formalizan el engaño en planificación de rutas como encontrar un camino que minimice la probabilidad de que un observador identifique el destino antes de llegar. Introducen el *último punto engañoso* (LDP), que, medido como fracción de camino completado, permite ordenar rutas por su capacidad de engañar. Distinguen dos estrategias clásicas: simulación (mostrar lo falso) y disimulación (ocultar lo verdadero).

**Por qué importa para NIVEN [I].** Da una métrica directa para la contrainteligencia: *en qué fracción de la ronda nuestro objetivo se vuelve identificable para un observador*. Si nuestras ejecuciones en B son identificables al 30% del tiempo de ronda, somos legibles. Si lo son al 85%, el rival juega a ciegas hasta tarde. Esa fracción es un número racional y se puede calcular de forma determinística con el reconocedor de 3.3 aplicado a nuestras propias grabaciones.

### 3.11 Legibilidad frente a predictibilidad

**Qué dice [A, D].** Dragan, Lee y Srinivasa (HRI 2013) muestran que predictibilidad y legibilidad son propiedades distintas del movimiento, y a menudo contradictorias. Un movimiento predecible coincide con lo que el observador espera dado el objetivo (inferencia de objetivo a acción). Un movimiento legible transmite el objetivo (inferencia de acción a objetivo). La tesis de Dragan (CMU 2015) extiende ese formalismo al engaño.

**Por qué importa para NIVEN [I].** En la robótica colaborativa la legibilidad es deseable. En contrainteligencia es exactamente lo que hay que minimizar frente al rival, y maximizar frente a los compañeros. Esto produce una tensión medible para un equipo: cuanto más claro le resulta el plan a los propios jugadores, más claro puede resultarle al rival que observa la grabación. NIVEN podría reportar ese *índice de exposición* sin juzgarlo: es información para el cuerpo técnico, no un defecto.

### 3.12 Control reflexivo

**Qué dice [M, D].** Vladimir Lefebvre desarrolló en la URSS la teoría de los juegos reflexivos y el *control reflexivo*: transmitir a un adversario la base para su decisión, de modo que elija "voluntariamente" lo que conviene a quien controla. Su *Sketch of Reflexive Game Theory* (1998) se presenta como una teoría orientada a predecir elecciones reales y no la decisión óptima. Hay una línea matemática actual en el Instituto de Ciencias del Control de la Academia Rusa de Ciencias (Novikov, Korepanov y Chkhartishvili, revisión de modelos reflexivos, arXiv 2018). De Goeij (*Parameters*, 2023) lo revisa como herramienta de análisis estratégico.

**Por qué importa para NIVEN [I].** Aporta vocabulario y una tradición distinta de la anglosajona para la misma idea de la enseñanza estratégica: el adversario no solo aprende, sino que puede recibir premisas falsas *diseñadas*. Para NIVEN el aporte es conceptual: separa "el rival tiene una tendencia" de "el rival quiere que creamos que tiene una tendencia". La literatura de Novikov et al. está en ruso; puede valer la pena revisarla en el original. [B: no se leyó el texto completo en esta sesión.]

### 3.13 Minimax en datos naturales: una prueba determinística

**Qué dice [A, D].** Palacios-Huerta (*Review of Economic Studies* 70, 2003) prueba las implicancias del teorema minimax con penales del fútbol profesional, un juego de suma cero entre dos jugadores en una sola jugada. Encuentra dos cosas consistentes con el equilibrio: las probabilidades de ganar son estadísticamente iguales entre estrategias, y las elecciones de los jugadores son serialmente independientes. Walker y Wooders (*AER* 2001) hicieron un análisis análogo con saques en tenis [M, D].

**Por qué importa para NIVEN [I].** Es probablemente el aporte más directamente implementable de todo el informe. Ofrece dos pruebas de "mezcla óptima" sobre datos de partidas:

1. **Igualdad de tasas de victoria entre opciones.** Si un equipo mezcla bien entre atacar A, B o medio, ganar debería ser igual de probable por cualquiera de las vías. Una diferencia significativa indica que el equipo elige alguna opción más o menos de lo que le conviene.
2. **Independencia serial.** Si la elección de la ronda *t* predice la de la ronda *t+1* (por ejemplo, "después de perder en B, van a A"), hay una regularidad explotable.

Las dos se pueden calcular con estadística exacta sobre conteos (prueba binomial o multinomial exacta, prueba de rachas) en aritmética racional, sin flotantes en el camino de decisión. Con muestras chicas el resultado natural es "no se rechaza la mezcla óptima", que es un ABSTAIN legítimo, no un fracaso.

**Límite [I].** En VALORANT la elección de sitio no es una sola jugada: hay *defaults* que se resuelven tarde. Habría que definir cuándo se considera tomada la decisión de sitio (por ejemplo, el primer paso del umbral de un reconocedor de 3.3). Esa definición tiene que quedar documentada, porque cambia los resultados.

### 3.14 Modelos mentales compartidos: la unidad de análisis

**Qué dice [A, D].** Cannon-Bowers, Salas y Converse (1993) proponen que el desempeño de un equipo experto se explica en parte por *modelos mentales compartidos* sobre la tarea y el equipo. Cuando son precisos, permiten que cada miembro prediga las necesidades y acciones de los demás, y se coordinan implícitamente. Un estudio con 20 jugadores de esports (*Proc. ACM HCI*; año no verificado) encontró que, para desarrollar cognición de equipo con desconocidos, los jugadores se apoyan en su experiencia de juego y en su comprensión de cómo dependen unos roles de otros.

**Por qué importa para NIVEN [I].** Obliga a decidir la unidad de análisis. ¿El rival es *un* agente con una política de equipo, o cinco agentes con políticas individuales coordinadas? La respuesta empírica probablemente es "las dos cosas en distintas fases de la ronda": un plan de equipo al principio y decisiones individuales al romperse el contacto. Albrecht y Stone (3.7) tratan el modelado de grupos como familia propia. Una consecuencia comprobable [B]: los equipos recién armados (como los muchos *rosters* nuevos de la temporada 2027) deberían mostrar menos coordinación implícita y más conducta individual legible.

### 3.15 Hanabi: ToM cooperativa

**Qué dice [A, D].** Bard et al. (*Artificial Intelligence* 280, 2020) proponen Hanabi como desafío para la IA porque combina juego puramente cooperativo e información imperfecta, y porque pone en primer plano el razonamiento sobre las creencias e intenciones de los demás agentes.

**Por qué importa para NIVEN [I].** Es una referencia para la cara cooperativa del problema. En VALORANT el uso de utilidad también es comunicación implícita entre compañeros: un humo en tal lugar le dice al equipo "vamos por acá". Esa misma señal es observable por el rival. Hanabi formaliza que una acción puede ser a la vez jugada y mensaje.

### 3.16 ToM aprendida: ToMnet

**Qué dice [A, D].** Rabinowitz et al. (ICML 2018) entrenan una red, ToMnet, que mediante metaaprendizaje construye modelos de los agentes que encuentra a partir solo de su conducta. Aprende un prior fuerte sobre conducta futura y, con pocas observaciones, refina predicciones sobre las características y estados mentales de cada agente. Supera tareas clásicas como la de Sally-Anne en mundos de cuadrícula simples.

**Por qué importa para NIVEN [I].** Es la alternativa aprendida a BToM, y por ahora conviene descartarla por dos razones. El metaaprendizaje requiere poblaciones grandes de agentes, y el conjunto de datos del hackathon tiene 857 series de VALORANT. Además, el resultado es un modelo opaco, lo que choca con el requisito de veredictos sellados y reproducibles. Queda documentada como alternativa considerada y rechazada, con su motivo.

### 3.17 ToM en modelos de lenguaje: un debate abierto

**Qué dice [A, D].** La evidencia está dividida:

- Kosinski (*PNAS*, 2024) evaluó 11 LLMs con 40 tareas de falsa creencia, cada una con controles de creencia verdadera y versiones invertidas. Reporta que los modelos más recientes resuelven una fracción sustancial de las tareas, comparable con niños de 6 años según estudios previos.
- Strachan et al. (*Nature Human Behaviour* 8, 2024) compararon modelos GPT y LLaMA2 con 1.907 personas. GPT-4 rindió al nivel humano o por encima al identificar pedidos indirectos, creencias falsas y desorientación, pero tuvo dificultades con los *faux pas*. Los autores destacan la necesidad de pruebas sistemáticas para no hacer comparaciones superficiales.
- Ullman (2023) muestra que variaciones pequeñas, que conservan los principios de la ToM, invierten resultados de éxito publicados. Propone que la hipótesis nula para evaluar la psicología intuitiva de los modelos debe ser escéptica, y que los fallos atípicos deben pesar más que las tasas promedio de éxito.

**Por qué importa para NIVEN [I].** Sea cual sea la posición en el debate, sostiene la arquitectura del README: el LLM narra resultados ya calculados y no infiere estados mentales. El argumento de Ullman es el más relevante para un motor forense: si un cambio trivial en la entrada puede invertir la atribución de creencias, esa atribución no puede ser un veredicto. Lo que sí puede hacer un LLM es traducir la partición de hipótesis a lenguaje de cuerpo técnico, con el veredicto ya sellado.

---

## 4. Síntesis: las cuatro hipótesis del README, frente a la literatura

| Hipótesis del README | Marco que la formaliza | Firma observable propuesta [I] | Prueba de refutación [I] |
|---|---|---|---|
| **Debilidad real** | Minimax (3.13), IRL (3.2) | Tasa de victoria desigual entre opciones, sostenida entre ventanas temporales | Igualdad de tasas no rechazada, o desigualdad que desaparece al condicionar por economía |
| **Ahorro de recursos** | IRL con recursos como estado latente (3.2) | El patrón aparece solo en ciertos estados económicos | El patrón persiste con la economía controlada |
| **Condicionamiento deliberado** | Enseñanza estratégica (3.9), control reflexivo (3.12), explotación segura (3.8) | Patrón estable en rondas de bajo valor y rupturas concentradas en rondas de alto valor | Rupturas distribuidas uniformemente entre rondas |
| **Ruido** | Hipótesis nula de todas las pruebas | Nada sobrevive a las pruebas exactas con la muestra disponible | (Es la hipótesis por defecto: no se refuta, se rechaza) |

El caso central de ABSTAIN [I]: cuando "debilidad real" y "ahorro de recursos" generan la misma conducta en la muestra (por ejemplo, porque el patrón solo se observó en rondas con poco dinero), el motor no debe desempatar. Debe reportar la clase de equivalencia y la observación que la rompería: "ver este patrón en un full buy".

---

## 5. Inventario de componentes derivados

Lista completa, sin orden de prioridad ni calendario. Cada ítem dice de qué marco sale y si puede ser determinístico.

**Motor de inteligencia**

1. **Grafo de zonas por mapa** con costos de traslado racionales. Es la base de 3.1, 3.3 y 3.10. Determinístico.
2. **Reconocedor de objetivo por diferencia de costo** (Ramírez–Geffner sobre el grafo). Produce una posterior sobre sitios en cada instante de la ronda. Determinístico si los costos y el parámetro de racionalidad son racionales.
3. **Prueba de mezcla óptima** (igualdad de tasas de victoria entre opciones). Estadística exacta sobre conteos, en `Fraction`.
4. **Prueba de independencia serial** (rachas o transición de Markov de orden 1 contra independencia). Exacta, en `Fraction`.
5. **Condicionamiento por estado económico** de toda prueba (eco, *force*, full buy, bonus). Separa la debilidad del ahorro de recursos.
6. **Detector de rupturas en rondas de alto valor** para la hipótesis de condicionamiento. Prueba de concentración sobre una clasificación de rondas por valor documentada de antemano.
7. **Estimador de predictibilidad** (entropía de elecciones por contexto) para decidir qué nivel de modelo aplicar, según de Weerd et al. 2022.
8. **Partición de hipótesis** como salida canónica: refutadas, sobrevivientes, distinguibles o no, y con qué dato se distinguirían.

**Motor de contrainteligencia**

9. **Índice de exposición propia:** fracción de ronda en la que nuestro objetivo cruza el umbral de identificabilidad, a partir del reconocedor (2) aplicado a nuestras grabaciones. Es la métrica LDP de Masters–Sardiña adaptada.
10. **Huella de predictibilidad propia:** las pruebas 3 y 4 aplicadas al propio equipo. Responde a la pregunta "qué patrón nuestro detectaría un rival que usara NIVEN".
11. **Tensión legibilidad interna frente a exposición externa:** reporte descriptivo, sin veredicto, a partir de Dragan et al.

**Salida y gobernanza**

12. **Costo de explotar** para cada recomendación: cuánto se pierde si el patrón era un cebo, siguiendo la idea de la explotación segura.
13. **Vigencia de cada hipótesis:** parche, grupo de mapas, roster y ventana temporal de los datos que la sostienen.
14. **Techo de profundidad documentado** (segundo orden), con la referencia de de Weerd et al. 2017 como justificación.
15. **Registro de alternativas descartadas** (ToMnet, LLM como inferidor) con su motivo, para la sección de metodología de la entrega.

---

## 6. Hipótesis falsables para medir contra GRID

Todas son **B** hasta que se midan.

- **H1.** Los equipos profesionales no rechazan la mezcla óptima de sitio en ataque cuando se agregan todos los estados económicos, pero sí la rechazan en algún estado económico específico.
  *Refutación:* no rechazo de la mezcla óptima en ningún estado económico con la potencia disponible. En ese caso, reportar la potencia: puede ser falta de muestra, no ausencia de efecto.
- **H2.** La independencia serial de la elección de sitio se rechaza con más frecuencia después de perder una ronda que después de ganarla. Sería una firma de conducta adaptativa (3.9).
  *Refutación:* tasas de rechazo iguales en ambos casos.
- **H3.** Las rupturas de patrón no se distribuyen uniformemente entre rondas; se concentran en rondas de alto valor.
  *Refutación:* distribución uniforme de las rupturas entre rondas. Si se observa esa distribución uniforme con potencia suficiente, la hipótesis de condicionamiento queda sin apoyo empírico en estos datos y debe documentarse como falsada.
- **H4.** El índice de exposición (componente 9) varía más entre mapas que entre equipos. Si es así, la exposición depende más de la geometría que del estilo.
  *Refutación:* varianza entre equipos mayor que entre mapas.
- **H5.** Los equipos con roster nuevo muestran un índice de exposición más bajo (se identifican antes) que los equipos estables, por menor coordinación implícita (3.14).
  *Refutación:* sin diferencia, o diferencia en sentido contrario.

---

## 7. KNOWN_LIMITATIONS

1. **Las inferencias de este informe no se midieron.** Todo lo marcado **I** es una propuesta de traducción de la literatura a VALORANT. Ninguna se verificó con datos GRID.
2. **Fuentes leídas en distinta profundidad.** La mayoría de los trabajos se verificaron en su resumen y en páginas oficiales de publicación. No se leyó el texto completo de Lefebvre, de Novikov et al. ni de Walker y Wooders.
3. **El supuesto de información completa de Ramírez–Geffner** no vale para reconstruir lo que *creía* el rival. Vale para lo que *hizo*, observado en la grabación.
4. **Muestras chicas.** Con unas decenas de rondas por equipo, mapa, lado y estado económico, muchas pruebas exactas no van a tener potencia. El resultado esperable en muchos casos es ABSTAIN. Es correcto, pero hay que comunicarlo bien en la demo para que no parezca que el sistema no funciona.
5. **Clasificación de rondas por valor (H3)** requiere una definición *a priori*. Si se define después de mirar los datos, la prueba queda contaminada.
6. **El momento en que se decide el sitio** (3.13) es una decisión de modelado con efecto sobre los resultados. Tiene que fijarse y documentarse antes de medir.
7. **Debate sobre ToM en LLMs.** Este informe no toma partido sobre si los LLMs "tienen" ToM. Solo concluye que, con la evidencia de fragilidad de Ullman, no deben producir veredictos.
8. **No se pudo leer el contenido de `docs/investigacion/` del repo NIVEN** durante esta sesión, por un límite de acceso a GitHub. Puede haber superposición con material existente.

---

## 8. Referencias

- Albrecht, S. V. y Stone, P. (2018). Autonomous agents modelling other agents: A comprehensive survey and open problems. *Artificial Intelligence*, 258, 66–95. https://arxiv.org/abs/1709.08071
- Baker, C. L., Saxe, R. y Tenenbaum, J. B. (2009). Action understanding as inverse planning. *Cognition*, 113(3), 329–349. https://doi.org/10.1016/j.cognition.2009.07.005
- Baker, C. L., Jara-Ettinger, J., Saxe, R. y Tenenbaum, J. B. (2017). Rational quantitative attribution of beliefs, desires and percepts in human mentalizing. *Nature Human Behaviour*, 1, 0064. https://cbmm.mit.edu/publications/rational-quantitative-attribution-beliefs-desires-and-percepts-human-mentalizing
- Bard, N. et al. (2020). The Hanabi challenge: A new frontier for AI research. *Artificial Intelligence*, 280, 103216. https://arxiv.org/abs/1902.00506
- Camerer, C. F., Ho, T.-H. y Chong, J.-K. (2002). Sophisticated experience-weighted attraction learning and strategic teaching in repeated games. *Journal of Economic Theory*, 104(1), 137–188. https://authors.library.caltech.edu/22058
- Camerer, C. F., Ho, T.-H. y Chong, J.-K. (2004). A cognitive hierarchy model of games. *Quarterly Journal of Economics*, 119(3), 861–898. https://econpapers.repec.org/RePEc:oup:qjecon:v:119:y:2004:i:3:p:861-898
- Cannon-Bowers, J. A., Salas, E. y Converse, S. (1993). Shared mental models in expert team decision making. En *Individual and Group Decision Making*. https://www.taylorfrancis.com/chapters/mono/10.4324/9780203772744-20
- De Goeij, M. W. (2023). Reflexive control: Influencing strategic behavior. *Parameters*, 53(4). https://press.armywarcollege.edu/parameters/vol53/iss4/14
- De Weerd, H., Verbrugge, R. y Verheij, B. (2017). Negotiating with other minds: the role of recursive theory of mind in negotiation with incomplete information. *JAAMAS*. https://link.springer.com/article/10.1007/s10458-015-9317-1
- De Weerd, H., Verbrugge, R. y Verheij, B. (2022). Higher-order theory of mind is especially useful in unpredictable negotiations. *JAAMAS*, 36(30). https://doi.org/10.1007/s10458-022-09558-6
- Dragan, A., Lee, K. y Srinivasa, S. (2013). Legibility and predictability of robot motion. *HRI '13*, 301–308. https://www.ri.cmu.edu/publications/legibility-and-predictability-of-robot-motion
- Dragan, A. (2015). *Legible Robot Motion Planning*. Tesis doctoral, CMU. https://kilthub.cmu.edu/articles/thesis/Legible_Robot_Motion_Planning/6720419
- Ganzfried, S. y Sandholm, T. (2015). Safe opponent exploitation. *ACM Transactions on Economics and Computation*, 3(2). (Versión de conferencia: EC 2012, 587–604.)
- Ganzfried, S. (2022). Safe equilibrium. https://arxiv.org/abs/2201.04266
- Georganas, S., Healy, P. J. y Weber, R. A. On the persistence of strategic sophistication. https://openaccess.city.ac.uk/id/eprint/12715/
- Gmytrasiewicz, P. J. y Doshi, P. (2005). A framework for sequential planning in multi-agent settings. *JAIR*, 24, 49–79. https://arxiv.org/abs/1109.2135
- Kosinski, M. (2024). Evaluating large language models in theory of mind tasks. *PNAS*, 121(45), e2405460121. https://doi.org/10.1073/pnas.2405460121
- Lefebvre, V. A. (1998). Sketch of reflexive game theory. https://web-archive.southampton.ac.uk/cogprints.org/741/
- Masters, P. y Sardiña, S. (2017). Deceptive path-planning. *IJCAI-17*, 4368–4375. https://doi.org/10.24963/ijcai.2017/610
- Ng, A. Y. y Russell, S. (2000). Algorithms for inverse reinforcement learning. *ICML*. https://aima.eecs.berkeley.edu/~russell/papers/ml00-irl.pdf
- Novikov, D., Korepanov, V. y Chkhartishvili, A. (2018). Reflexion in mathematical models of decision-making. https://arxiv.org/abs/1801.07121
- Palacios-Huerta, I. (2003). Professionals play minimax. *Review of Economic Studies*, 70(2), 395–415. https://doi.org/10.1111/1467-937X.00249
- Rabinowitz, N. C. et al. (2018). Machine theory of mind. *ICML*, PMLR 80, 4218–4227. https://proceedings.mlr.press/v80/rabinowitz18a.html
- Ramírez, M. y Geffner, H. (2010). Probabilistic plan recognition using off-the-shelf classical planners. *AAAI*, 1121–1126. https://doi.org/10.1609/aaai.v24i1.7745
- Skalse, J. y Abate, A. (2024). Partial identifiability and misspecification in inverse reinforcement learning. https://arxiv.org/abs/2411.15951
- Strachan, J. W. A. et al. (2024). Testing theory of mind in large language models and humans. *Nature Human Behaviour*, 8(7), 1285–1295. https://doi.org/10.1038/s41562-024-01882-z
- Estudio sobre cognición de equipo en esports con 20 jugadores. *Proc. ACM Hum.-Comput. Interact.* https://doi.org/10.1145/3449123 [M: título, autores y año no verificados; solo se leyó el resumen.]
- Ullman, T. (2023). Large language models fail on trivial alterations to theory-of-mind tasks. https://arxiv.org/abs/2302.08399
- Walker, M. y Wooders, J. (2001). Minimax play at Wimbledon. *American Economic Review*, 91, 1521–1538. [M: citado vía material docente, no consultado directamente.]
