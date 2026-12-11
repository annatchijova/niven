*Español · [English](dominio-hackathon-y-perfilamiento_EN.md)*

# VALORANT: juego, actores, roles y perfilamiento para NIVEN

**Proyecto:** NIVEN — investigación de dominio, fase de concepto
**Documento:** 02 de 02
**Fecha:** 2026-11-30
**Autoría:** pregunta, alcance y decisiones de Anna Tchijova; redacción de Claude (Anthropic).

---

## 0. Estatus epistémico y leyenda

La leyenda es la misma que la del documento 01.

| Etiqueta | Significado |
|---|---|
| **A** | Confianza alta: fuente primaria o varias secundarias concordantes, verificada en esta sesión. |
| **M** | Confianza media: una sola fuente secundaria, o conocimiento general no verificado en esta sesión. |
| **B** | Confianza baja: conjetura. |
| **D** | Documentado en la fuente. |
| **I** | Inferencia propia de este informe. |

**Advertencia de vigencia.** VALORANT cambia con cada parche: agentes, armas, grupo de mapas. Todo dato de juego de este documento vale para la fecha indicada y debe volver a verificarse antes de la entrega.

---

## 1. El hackathon, solo lo que condiciona el diseño

### 1.1 Categoría

NIVEN apunta a la **Categoría 1 (VAL/GC): VALORANT Tactical Scouting, Utility Placement & Operator Profiler**. Es una herramienta de *scouting* e inteligencia táctica para el cuerpo técnico de VALORANT profesional y de Game Changers. Ofrece tres caminos: (a) motor de análisis de colocación y uso de habilidades, (b) perfilador de tendencias con el Operator y de francotiradores, o (c) una idea original de *scouting* de nivel profesional [A, D]. NIVEN encaja en (c), con la opción de incorporar (a) y (b) como módulos.

### 1.2 Fechas y requisitos

- **Cierre:** 12 de enero de 2027, 11:00 PST [A, D].
- **Requisito técnico:** la aplicación debe funcionar y usar al menos una herramienta de JetBrains [A, D].
- **Entrega:** repositorio público con licencia de código abierto en la raíz, demo accesible, descripción de las herramientas JetBrains usadas, texto de metodología y video público de hasta 3 minutos [A, D]. Se recomienda incluir las carpetas `.idea`, `.junie` o `.air` en el commit [A, D].
- **Premio extra opcional:** "Best AI-Powered Workflow Story", un caso de estudio o video sobre cómo las herramientas de IA o de JetBrains dieron forma al desarrollo [A, D]. [I] El trabajo multimodelo con auditoría cruzada encaja bien en este formato, siempre que pase por Junie o JetBrains Air.

### 1.3 Criterios de evaluación

Son cinco [A, D]: implementación técnica, diseño (producto completo y no prueba de concepto), impacto potencial (un problema real para una audiencia real), calidad de la idea (originalidad) y presentación (que el video muestre el proyecto de punta a punta).

### 1.4 Jurado

El jurado tiene ocho personas de Cloud9 y cinco de JetBrains [A, D]. Por Cloud9 incluye al CEO, al head coach de League of Legends, al subgerente general, un gerente de ingeniería de software, un ingeniero de IA y personal de negocios, alianzas y eventos [A, D].

[I] La lista publicada no incluye a nadie del cuerpo técnico de VALORANT. Si es así, el video tiene que explicar el problema táctico a personas que quizá no juegan VALORANT a nivel profesional. "Calidad de la idea" y "presentación" pesan más de lo habitual para una herramienta tan técnica.

### 1.5 Datos: reglas de uso que no se pueden romper

Los datos de GRID del repositorio *starter* **solo pueden usarse para el proyecto del hackathon y durante el hackathon**. No pueden redistribuirse, subirse al repositorio del proyecto (ni siquiera si es privado) ni usarse comercialmente. El README del *starter* lo prohíbe de forma explícita [A, D].

[I] Consecuencias para NIVEN:

- `.gitignore` con la ruta de datos desde el primer commit, y una prueba de CI que falle si aparece algún `.jsonl.zst` en el árbol.
- La demo pública no puede servir datos crudos. Puede servir veredictos derivados, pero conviene leer la regla oficial completa antes de publicar incluso resultados agregados.
- Los datos sintéticos para pruebas tienen que generarse, no recortarse de los reales.

### 1.6 Antecedentes: qué ganó en la primera edición

La primera edición (diciembre de 2025 a febrero de 2026) tuvo cuatro categorías: asistente de coach integral, generador automático de informes de *scouting*, asistente de draft de LoL y minijuego [A, D].

- **Generador de *scouting* (ganador): Spector.** Visualización de jugadas sobre el mapa, mapas de calor de sitios y de *plant*, detección de patrones como *lurkers*, apoyo al veto de mapas, seguimiento de patrones de uso de habilidades y reproducción 2D de rondas [A, D]. El análisis predictivo de cómo jugará el rival figuraba como objetivo futuro, no como funcionalidad [A, D]. El producto no tenía funciones de LLM [A, D].
- **Asistente de coach (ganador): C9 StratOS.** El núcleo era un informe de coaching por mapa: datos resumidos enviados a Gemini, que generaba el informe [A, D]. Reconoció problemas en el mapa de calor, con puntos fuera de los límites del mapa [A, D].
- Otros proyectos presentados en la primera edición: VORACLE, ValoML, TiltScope y C9 Gameplan, todos de *scouting*, predicción o simulación [M, D].

[I] **Diferenciación.** Los ganadores anteriores responden "qué hace el rival" (mapas de calor, frecuencias, resúmenes generados por LLM). Ninguno responde "por qué lo hace y si se puede distinguir entre explicaciones", ni "qué revelamos nosotros". Ese es el hueco que cubre NIVEN. Además, el camino "LLM que produce el informe" ya ganó una vez. Repetirlo no suma originalidad. Invertirlo (núcleo determinístico, LLM solo como narrador) es en sí un argumento de diseño que puede presentarse ante el jurado.

---

## 2. Contexto de Cloud9: por qué importa ahora

### 2.1 VCT y la temporada 2027

- Riot pasó a un formato abierto para 2027. Las ligas internacionales bajaron de 10 a 8 equipos asociados (*partners*), con 32 en total [A, D].
- **Cloud9 no fue elegido como partner para 2027–2028** [A, D]. Era partner desde 2023 [A, D]. Declaró que sigue compitiendo y que "no se va" [A, D].
- En la Kickoff de Américas, EMEA y Pacífico juegan 12 equipos: 8 partners y 4 que llegan por clasificatorias abiertas [A, D]. Después de la Kickoff, los resultados son la única vía a Cups, Masters y Champions [A, D].
- La temporada 2026 de Cloud9 fue mala: no llegó a *playoffs* en ninguna etapa de Américas ni jugó eventos internacionales [M, D]. Cayó en el *play-in* de la Stage 2 contra BESTIA, un equipo de segunda división [A, D].
- **Plantel 2027:** el 7 de noviembre de 2026 Cloud9 completó un plantel nuevo. FireBallOps es el único jugador que sigue del plantel de 2026; se suman alym, Derrek, nightz y GLYPH [A, D]. Juega como invitado en la etapa clasificatoria de la Kickoff de Américas [A, D].

[I] **Lectura para NIVEN.** En un circuito abierto, Cloud9 va a enfrentar muchos rivales nuevos o poco documentados, con pocas partidas en GRID. Una herramienta que necesita mucha historia del rival rinde poco en ese escenario. Una herramienta que dice con precisión *qué se puede y qué no se puede concluir con los pocos datos que hay* (con ABSTAIN como salida de primera clase) responde exactamente al problema de Cloud9 en 2027. Ese es el argumento de impacto para el criterio de "problema real, audiencia real".

[I] Lo mismo vale para la contrainteligencia: con un plantel enteramente nuevo, Cloud9 todavía no tiene patrones públicos. Medir qué empiezan a revelar sus primeras partidas tiene valor inmediato.

### 2.2 Game Changers

- Game Changers es el circuito oficial de VALORANT para mujeres y otros géneros marginados [A, D].
- Cloud9 tomó el plantel de Ghost Gaming GC y debutó con sus colores el 13 de julio de 2026, en la Stage 2 de Norteamérica [A, D]. El mejor resultado previo de ese plantel fue un tercer puesto en la Stage 1 de Norteamérica 2025 [A, D].
- El campeonato mundial 2026 se jugó en São Paulo y lo ganó **KRÜ Blaze**, un equipo argentino, 3-2 contra Gentle Mates GC. Fue el primer título internacional de una organización latinoamericana en el circuito [A, D].
- Desde 2027 la final de Game Changers se integra a VALORANT Champions, en Austin [A, D].
- En 2027, un equipo no partner que clasifique al campeonato de Game Changers recibe un incentivo adicional de 100.000 dólares [A, D].

[I] Los datos GRID del *starter* cubren Game Changers de 2025 y 2026 en casi todas las regiones [A, D]. Es la parte del conjunto de datos más cercana en el tiempo, y la que incluye directamente a "Cloud9 GC".

---

## 3. El juego

### 3.1 Estructura básica

Conocimiento general, **[M]** salvo que se indique otra cosa:

- Cinco contra cinco. Un equipo ataca y otro defiende.
- Los atacantes intentan plantar la *spike* (la bomba) en uno de los sitios del mapa y protegerla hasta que explote. Los defensores intentan impedir el *plant* o desactivarla.
- Una ronda se gana eliminando al equipo rival, con la explosión de la *spike* o con su desactivación. Si se acaba el tiempo sin *plant*, ganan los defensores.
- Gana el mapa el primero que llega a 13 rondas. Los equipos cambian de lado después de 12 rondas. Con 12-12 hay prórroga y se gana por dos.
- Las series profesionales son al mejor de 3 o de 5 mapas, con un proceso de veto en el que cada equipo elimina y elige mapas.

### 3.2 Economía

Los números base de la economía no cambian desde el lanzamiento [A, D; varias fuentes concordantes, verificadas contra el parche 13.06]:

| Concepto | Créditos |
|---|---|
| Inicio de cada mitad (ronda de pistolas) | 800 |
| Ronda ganada | 3.000 |
| Ronda perdida, primera consecutiva | 1.900 |
| Ronda perdida, segunda consecutiva | 2.400 |
| Ronda perdida, tercera consecutiva o más | 2.900 |
| Eliminación | 200 |
| *Plant* de la *spike* (a cada atacante, gane o pierda) | 300 |
| Máximo acumulable | 9.000 |

- Un jugador que sobrevive a una ronda perdida sin haber plantado (atacante) o después de la explosión (defensor) recibe 1.000 fijos en lugar de la bonificación por derrota [M, D].
- El contador de derrotas se reinicia al ganar una ronda [A, D].

[I] **Por qué es central para NIVEN.** La economía es el único estado latente de "recursos" que GRID expone casi directamente: dinero por equipo e inventario por jugador [A, D]. Es la variable que permite separar "debilidad" de "ahorro de recursos" (documento 01, §4). Es también la base para clasificar rondas por valor (documento 01, H3).

### 3.3 Armas relevantes

- **Operator:** francotirador de 4.700 créditos, el arma más cara del juego [A, D]. Mata de un disparo al cuerpo a cualquier distancia: 150 de daño al cuerpo, contra 150 de vida máxima con escudo pesado [A, D]. Tiene una cadencia de 0,6 disparos por segundo, más de 1,5 segundos entre tiros, así que fallar un disparo se castiga mucho [M, D]. Riot lo describió como el desafío táctico más difícil de superar para un equipo, que exige planificación estratégica y uso inteligente de la utilidad [A, D, notas del parche 1.09].
- **Outlaw:** francotirador de 2.400, alternativa barata al Operator [M, D].
- **Marshal:** francotirador de 950 [M, D].
- **Bandit:** pistola nueva de 600 créditos, la primera arma secundaria agregada desde el lanzamiento. Llegó con la temporada 2026 [A, D].

[I] El Operator concentra tres cosas que interesan a NIVEN: una decisión económica grande y observable (comprarlo o no), una ubicación (qué ángulo sostiene) y un efecto sobre el rival, que tiene que gastar utilidad para neutralizarlo. Un perfilador del Operator es inteligencia sobre una sola pieza con mucha influencia. El *blueprint* (b) del hackathon apunta exactamente a eso.

### 3.4 Agentes y roles

- Hay cuatro roles: **Duelista, Iniciador, Controlador y Centinela** [A, D].
  - *Duelistas*: diseñados para ganar enfrentamientos individuales y entrar primero.
  - *Iniciadores*: obtienen información y preparan la entrada (reconocimiento, cegadoras, *stuns*).
  - *Controladores*: cortan líneas de visión con humos y controlan el espacio.
  - *Centinelas*: sostienen zonas, protegen flancos y retrasan el avance rival.
- Número de agentes: 29 a mediados de 2026, el último Miks (marzo de 2026) [A, D]. Una fuente de octubre de 2026 cuenta 30 (9 duelistas, 7 iniciadores, 7 controladores y 7 centinelas) [M, D; no se verificó cuál es el agente 30].
- Cada agente tiene tres habilidades propias y una definitiva [M, D].
- La regla práctica es un duelista, un iniciador, un controlador y un centinela, más un quinto según el mapa [M, D]. En el juego profesional son comunes los dos controladores o dos iniciadores [M, D].
- **Meta en Champions 2026 (Shanghái):** Omen fue el agente más elegido, con un 62,74% de *pick rate*, y apareció en las cinco composiciones más jugadas. Neon fue el duelista destacado del torneo, y Chamber volvió a aparecer [A, D].

[I] Para NIVEN, el rol define qué se puede inferir de cada jugador. La utilidad de un controlador revela la intención del equipo (dónde corta la visión, por dónde quiere entrar). La de un centinela revela la estructura defensiva y la confianza en cada sitio. Por eso el suplemento de habilidades del *starter* (posición y dirección de mirada en cada uso) [A, D] es la fuente más rica de señal de intención.

### 3.5 Mapas

- El grupo competitivo tiene siempre siete mapas y rota cada acto [A, D]. La rotación afecta a Competitivo, Premier y al juego profesional (VCT) [A, D].
- Rotaciones de 2026 [A, D]: en el Acto 1, Breeze entró y salió Sunset. En el Acto 2 volvieron Fracture y Lotus, y salieron Abyss y Corrode. En el Acto 3 salió Bind y volvió Ascent; ese cambio se hizo en medio de la Stage 1, así que los equipos tuvieron menos repeticiones oficiales en Ascent.
- **Summit** es un mapa nuevo de 2026: dos sitios, tres carriles y tres muros que se pueden bajar (en A, en B y en medio) y que alteran el mapa de forma permanente durante la ronda [A, D]. Fue el mapa más elegido en Champions 2026 [A, D].
- Grupo del Acto 6 de 2026 (octubre): Haven, Lotus, Summit, Sunset, Abyss, Corrode y Bind [M, D; una sola fuente].

[I] **Consecuencia para el diseño.** Los datos del *starter* abarcan 2025 y 2026, con al menos seis grupos de mapas distintos. Toda hipótesis tiene que llevar el mapa y el parche. Agregar entre parches puede producir patrones falsos, porque el juego cambió. Summit, además, rompe el supuesto de mapa estático del reconocedor de rutas (documento 01, §3.3): el grafo de zonas cambia cuando se baja un muro. Para la primera versión es razonable dejarlo fuera o tratarlo con un grafo condicionado al estado de los muros, documentando la decisión.

### 3.6 Anatomía de una ronda como juego secuencial con información incompleta

Descripción **[M]** de vocabulario táctico corriente, y **[I]** de su correspondencia con la observabilidad en GRID.

| Fase | Decisión | Información oculta para el rival | Qué registra GRID |
|---|---|---|---|
| Compra | Cuánto gastar: *full buy*, *force*, eco, *bonus* | Composición exacta de la compra | Dinero del equipo e inventario por jugador; no hay evento de compra [A, D] |
| Preparación (defensa) | Distribución en sitios: estándar, *stack*, retake | Posiciones | Posición `{x, y}` de cada jugador [A, D] |
| Default (ataque) | Control del mapa sin comprometer el sitio | Sitio final | Posiciones y habilidades usadas |
| Información | Uso de iniciadores, *lurk* | Qué sabe cada equipo | Uso de habilidades con posición y mirada (suplemento) [A, D] |
| Ejecución o rotación | Comprometerse con un sitio, o rotar | Momento y sitio | Secuencia de posiciones y de bajas |
| Post-*plant* / *retake* | Posiciones de cruce de fuego, uso de utilidad | Ubicación de los defensores | Eventos de *plant*, desactivación y explosión [A, D] |

[I] Es el escenario de BToM (documento 01, §3.1): agentes que se mueven en un espacio con visibilidad parcial y deciden con información incompleta. La diferencia práctica es que NIVEN trabaja con la grabación completa después del hecho. Para inteligencia, eso alcanza. Para modelar lo que *creía* cada equipo hace falta reconstruir la visibilidad, que GRID no da directamente.

---

## 4. Personajes humanos y roles de equipo

### 4.1 Roles de jugador

Vocabulario de uso común, **[M]**:

- **IGL** (*in-game leader*): llama las jugadas en tiempo real. En Cloud9 2026 lo era Zellsis [A, D].
- **Entry:** el primero en entrar al sitio, casi siempre con un duelista.
- **Lurker:** juega lejos del grupo para cortar rotaciones o atacar por el flanco.
- **Anchor:** el defensor que sostiene un sitio solo o con poca ayuda.
- **Jugador de Operator:** a menudo un rol propio, no siempre ligado a un agente fijo.
- **Flex:** cambia de rol según el mapa. En Champions 2026, un jugador jugó 14 agentes distintos en los cuatro roles [A, D].

[I] El rol táctico y el rol de agente no coinciden necesariamente. Un perfil útil separa las dos cosas: qué agente juega y qué función cumple en la ronda (por ejemplo, el primero en morir, el último en rotar o el que más rondas juega lejos del grupo).

### 4.2 Cuerpo técnico

- El trabajo del analista varía mucho de un equipo a otro. Suele cubrir lo que el coach o el IGL no alcanzan a ver o no dominan [A, D, entrevista a un analista de VALORANT].
- Un exanalista lo resume así: el objetivo es entender al rival y dejar al equipo preparado para ganarle [M, D].
- La revisión de VODs es central en el trabajo técnico [M, D].
- Hoy, las herramientas de análisis profesional se apoyan en grabaciones de *scrims* y partidas (por ejemplo, Augment para *scrims*) [M, D]. El sistema de *replay* del cliente de VALORANT se limita a las partidas propias y no cubre partidas profesionales [M, D].

[I] El usuario real de NIVEN es el analista o el coach, no el jugador. La salida tiene que entrar en su flujo de preparación: un informe previo a la serie que diga qué se puede afirmar, qué no y qué mirar en el VOD para resolver lo que quedó en ABSTAIN. Esto último es un aporte concreto: NIVEN puede indicar *qué rondas concretas mirar* para desempatar hipótesis.

---

## 5. Datos GRID del *starter*

### 5.1 Qué hay

- **VALORANT:** 857 series y 2.078 mapas. Cubre la VCT Américas 2025 (Kickoff, Stage 1 y Stage 2), Masters Toronto 2025 y Game Changers 2025–2026 en Norteamérica, Brasil, LATAM, EMEA, Japón, Corea, SEA, Pacífico y Oceanía, además del campeonato de Game Changers 2025 [A, D].
- **Formato:** un archivo `.jsonl.zst` por serie. Cada línea trae un sobre con `id`, `occurredAt` (UTC, en milisegundos), `sequenceNumber` y una lista de eventos. Cada evento incluye `seriesState`, `seriesStateDelta` e `includesFullState` [A, D].
- **Eventos de VALORANT:** uso de habilidades, daño y bajas; inicio y fin de ronda y de *freezetime*; *plant*, desactivación y explosión; recogida y descarte de objetos; captura de orbes de definitiva; eventos de serie y de mapa [A, D].
- **Estado:** a nivel de equipo, lado, marcador, bajas y dinero. A nivel de jugador, agente, bajas, muertes, inventario, habilidades, posición, si está vivo y vida actual. A nivel de mapa, límites (`map.bounds`) y acciones de draft [A, D].
- **Posiciones:** `{x, y}` en centímetros [A, D].
- **Suplemento de habilidades:** en cada uso, posición 3D del jugador, dirección de mirada y velocidad, interpoladas desde muestras tomadas unas cinco veces por segundo [A, D].

### 5.2 Qué no hay o qué falla

- **No hay esquema de eventos de compra** para VALORANT [A, D]. La compra se infiere por diferencias de inventario y dinero.
- **Muestreo bajo en la VCT Américas 2025:** las posiciones se muestrean una vez por segundo en lugar de cinco [A, D].
- **Eventos revertidos:** un `!` antes de la acción revierte un evento anterior. Los mapas abandonados siguen en el flujo hasta un `series-!started-game` [A, D]. El *replay* tiene que procesar las reversiones.
- **Huecos:** algunas series no tienen un mapa o el evento `team-won-series`. La serie `2855902` está invalidada [A, D].
- **Nombres:** los equipos pueden cambiar de nombre a mitad de una serie, y dos equipos pueden compartir nombre. Hay que identificar por ID [A, D].
- **Tamaño:** el repositorio completo pesa unos 1,4 GB. Los datos de VALORANT sin comprimir ocupan unos 160 GB, así que hay que procesarlos en *streaming* [A, D].
- **No hay sonido, visión ni comunicaciones** [I, por ausencia en el esquema documentado]. Lo que cada jugador sabía en cada momento hay que reconstruirlo.

### 5.3 Proyectos anteriores y problemas conocidos

- La calibración de coordenadas a la imagen del mapa fue el mayor obstáculo de Spector [A, D].
- C9 StratOS reportó puntos del mapa de calor fuera de los límites [A, D] y unos 5 GB de datos por serie [A, D].

[I] `map.bounds` está en el estado del mapa. Usarlo para normalizar, y validar que todas las posiciones caigan dentro de los límites como prueba automática, evita el error que tuvieron dos proyectos anteriores.

---

## 6. Política de Riot: dónde está el límite

- La política de la API pública de VALORANT para desarrolladores lista como **caso de uso no aprobado** el *scouting*, definido como ver las estadísticas de un rival antes de que empiece la partida [A, D]. También prohíbe superposiciones con datos en tiempo real que cambien la conducta de un jugador durante la partida. Las herramientas aprobadas informan por reflexión, aprendizaje y coaching entre partidas [A, D].
- Las reglas de integridad incluyen no quitar decisiones de juego (se pueden destacar decisiones importantes y ofrecer varias opciones) y no desanonimizar jugadores [A, D].

[I] **Lectura.** Esa prohibición está en la política de la API pública, que cubre datos de partidas clasificatorias de jugadores. El hackathon usa datos de esports profesionales de GRID, el proveedor oficial de datos de la VCT, y la Categoría 1 pide explícitamente una herramienta de *scouting*. No parece haber conflicto. De todos modos conviene:

- No usar la API pública de Riot para nada en NIVEN.
- Presentar NIVEN como herramienta de **preparación entre partidas**, nunca de uso en vivo.
- Dejar escrito en la documentación que no desanonimiza a nadie y que solo usa nombres de jugador públicos de las transmisiones profesionales.
- Si se usa la idea de "ofrecer opciones en lugar de quitar decisiones", que la salida de recomendación (documento 01, componente 12) presente alternativas con su costo, no una orden.

Esto es **[B]** como interpretación jurídica: no soy abogado y no leí las reglas oficiales completas del hackathon. Antes de entregar, vale la pena confirmarlo en la página de *Official Rules* o en el Discord de Cloud9.

---

## 7. Perfilamiento: qué se puede perfilar con estos datos

Clasificación **[I]** según observabilidad en GRID. "Directo" significa un campo o evento; "derivado", que se calcula; "reconstruido", que requiere un modelo con supuestos.

### 7.1 Por jugador

| Rasgo | Observabilidad | Comentario |
|---|---|---|
| Grupo de agentes por mapa y lado | Directo | Base de todo perfil |
| Posición en la preparación (defensa) | Derivado | Agrupar posiciones al final del *freezetime* |
| Tendencia a los duelos iniciales (primera baja o primera muerte) | Derivado | Orden de eventos de baja |
| Uso del Operator: ángulo, momento de reposición, compra en estados económicos | Derivado | *Blueprint* (b). Inventario y posición |
| Patrón de habilidades: dónde, cuándo y hacia dónde mira al usar cada una | Directo (suplemento) | *Blueprint* (a) |
| Rol táctico: *lurker*, *entry*, *anchor* | Derivado | Distancia al centroide del equipo, orden de muerte |
| Lo que el jugador sabía al decidir | Reconstruido | Requiere modelo de visibilidad. Alto costo |

### 7.2 Por equipo

| Rasgo | Observabilidad | Comentario |
|---|---|---|
| Preferencia de sitio en ataque, por economía | Derivado | Documento 01, pruebas 3 y 5 |
| Independencia serial de las elecciones | Derivado | Documento 01, prueba 4 |
| Momento de la ejecución (fracción de ronda) | Derivado | Distribución de tiempos de *plant* |
| Estilo de defensa: *stack* o retake | Derivado | Cantidad de defensores por sitio al final de la preparación |
| Índice de exposición propia | Reconstruido | Documento 01, componente 9. Requiere el reconocedor de rutas |
| Rupturas de patrón en rondas de alto valor | Derivado | Documento 01, H3 |
| Draft y veto de mapas | Directo (`draftActions`) | Base para predecir el veto |

### 7.3 Qué no conviene perfilar

[I] Rasgos psicológicos de jugadores individuales ("se inclina bajo presión", "*tilt*"). No son observables en GRID, se infieren desde resultados con mucho ruido y, si se publican sobre personas identificadas por nombre, pueden ser injustos para ellas. Un proyecto de la primera edición, TiltScope, fue en esa dirección [M, D, por el nombre y la descripción]. NIVEN puede diferenciarse explícitamente: perfila decisiones y patrones de equipo, no estados emocionales de personas.

---

## 8. Inventario de lo que NIVEN puede ofrecer

Lista completa sin orden de prioridad. Cada ítem incluye el criterio del jurado al que apunta y el riesgo principal [I].

| # | Oferta | Criterio que favorece | Riesgo principal |
|---|---|---|---|
| 1 | **Partición de hipótesis con ABSTAIN accionable** ("no se distingue A de B; se distinguiría viendo C"). Es el núcleo de NIVEN | Calidad de la idea | Que en la demo parezca que "no detecta nada" |
| 2 | **Lista de rondas a revisar en el VOD** para resolver cada ABSTAIN | Impacto, diseño | Necesita un buen enlace a timestamps o a eventos |
| 3 | **Pruebas exactas de mezcla óptima e independencia serial**, por mapa, lado y economía | Implementación técnica | Potencia baja con pocas series |
| 4 | **Perfilador del Operator**: compra por estado económico, ángulos sostenidos, reacción del rival (gasto de utilidad contra el Operator) | Encaja con el *blueprint* (b) | Muestra chica por jugador |
| 5 | **Motor de utilidad como señal de intención**: qué habilidad, dónde y hacia dónde, como evidencia de sitio objetivo | Encaja con el *blueprint* (a) | Calibración de coordenadas |
| 6 | **Índice de exposición propia (contrainteligencia)**: en qué fracción de ronda se vuelve identificable nuestro sitio | Calidad de la idea, impacto para el plantel nuevo de Cloud9 | Depende del reconocedor de rutas, que es la pieza más costosa |
| 7 | **Huella de predictibilidad propia**: las pruebas del ítem 3 aplicadas a Cloud9 o a Cloud9 GC | Impacto directo para el cliente | Tiene que presentarse con cuidado ante el jurado de Cloud9 |
| 8 | **Detector de condicionamiento**: rupturas concentradas en rondas de alto valor | Calidad de la idea | La clasificación de rondas debe fijarse antes de mirar los datos |
| 9 | **Vigencia de cada hipótesis** por parche, grupo de mapas y plantel | Diseño (producto serio) | Ninguno técnico; es disciplina |
| 10 | **Veredictos sellados con SHA-256 y JSON canónico**, reproducibles por el jurado | Implementación técnica | Explicarlo en 10 segundos de video |
| 11 | **Narrador LLM sin autoridad**, que traduce la partición al lenguaje del cuerpo técnico | Presentación | Que el jurado lo confunda con los proyectos "LLM que genera el informe" |
| 12 | **Modo Game Changers**: los mismos análisis sobre el circuito GC 2025–2026, que es la parte más reciente de los datos e incluye a Cloud9 GC | Impacto, cubre la categoría VAL/GC completa | Patrones distintos por región |
| 13 | **Prueba automática de límites del mapa** con `map.bounds` | Diseño | Ninguno |
| 14 | **Historia del flujo de trabajo multimodelo con auditoría cruzada** para el premio extra | Premio "AI-Powered Workflow Story" | Tiene que pasar por Junie o JetBrains Air para calificar |

---

## 9. Preguntas abiertas que conviene resolver antes de diseñar

Estas preguntas no se pueden contestar sin mirar los datos o las reglas, y cambian el diseño.

1. ~~¿Cuántas rondas por equipo, mapa, lado y estado económico hay en la práctica?~~ **Resuelto empíricamente, ver §9.1.**
2. ¿Qué cobertura tiene Cloud9 GC dentro de los datos? Si es buena, el modo Game Changers puede ser el caso principal de la demo.
3. ~~¿Se pueden reconstruir las compras con precisión a partir de las diferencias de inventario y dinero?~~ **Resuelto empíricamente, ver §9.1 — la pregunta estaba mal planteada.**
4. ¿Las reglas oficiales permiten mostrar en la demo pública resultados derivados de los datos GRID, como tablas de veredictos por equipo?
5. ¿Hace falta que el *replay* procese las reversiones (`!`) desde el primer día, o se pueden filtrar las series que las tengan?

### 9.1 Verificación empírica contra los datos reales (2026-12-08)

El *starter* de GRID (`stl-hackathon-2026-grid-starter`) se clonó fuera del repo de NIVEN, en `../hackathon-data/`, siguiendo la regla de licencia del propio README del *starter* (no puede vivir dentro del repo del proyecto, ni siquiera privado). Confianza **A** para lo que sigue: medido contra los archivos reales, no contra el README.

**Pregunta 1 — volumen de rondas por equipo/mapa/lado.** `meta/teams.csv` tiene a Cloud9 (`team_id=79`, VCT Américas) con 19 series y a Cloud9 GC (`team_id=3429`) con 9 series, 2026-07-13 a 2026-09-02. Cruzando `meta/games.csv` por esos dos IDs: **28 series, 66 mapas jugados**, parejo entre lados (33 como atacante, 33 como defensor). Por mapa: Lotus 20, Haven 12, Pearl 8, Ascent 4, Icebox 4, y el resto (Fracture, Abyss, Split, Corrode, Summit, Bind, Sunset) entre 1 y 3. **Conclusión:** solo Lotus tiene volumen para pruebas exactas con alguna potencia una vez que se corta por lado y estado económico; el resto de los mapas cae en ABSTAIN casi por diseño con esta muestra. El nivel 1 tiene que fijar esto como restricción, no como sorpresa de la demo.

**Pregunta 3 — reconstrucción de compras.** Estaba mal planteada: no hace falta reconstruir nada por diferencia de inventario. Se confirmó leyendo el estado completo (`includesFullState`) de rondas reales (serie `2748746`) que cada jugador trae directamente `money`, `loadoutValue` y `netWorth` en su estado por ronda — GRID ya calcula el valor de lo comprado, no solo el dinero disponible. Se confirmó además, por conteo exhaustivo de tipos de evento en esa serie, que **no existe** `player-purchased-item` para VALORANT (sí para LoL). La variable de economía del documento 01 (§4) está disponible directa, sin inferencia, y es más barata de implementar de lo que este documento asumía en §1.5 y en la tabla de la sección 3.6.

**Qué queda igual:** el `.gitignore` y la prueba de CI que impidan que un `.jsonl.zst` entre al árbol del repo (§1.5) siguen siendo necesarios tal como estaban planteados; esto solo cambia la dificultad de un componente, no la regla de licencia.

### 9.2 Pooling entre parches: qué se verificó y qué no (2026-12-09; actualizado 2026-12-11)

Este documento advierte en §3.5 que "agregar entre parches puede producir patrones falsos, porque el juego cambió". En la base actual, Lotus tiene 14 parches (`10.00`-`13.05`), Haven 15 (`10.03`-`13.04`) y Split 8 (`10.05`-`13.02`), con entre 1 y 12 partidas por parche. El script reproducible [`scripts/check_patch_pooling.py`](../../scripts/check_patch_pooling.py) compara los grupos `10.x` y `13.x`; no vuelve a ejecutar los engines por parche.

- **Rango exterior de coordenadas.** `niven.engine.zones` clasifica Lotus sobre `y` y Haven/Split sobre `x`. El script compara mínimos y máximos en ese eje; las dos ventanas comparten rango en los tres mapas:

  | Mapa (eje) | `10.x` | `13.x` | Diferencia absoluta de extremos |
  |---|---:|---:|---:|
  | Lotus (`y`) | `[-5455.324, 6513.538]` | `[-5455.322, 6513.538]` | `(0.002, 0.000)` |
  | Haven (`x`) | `[-3057.471, 7356.292]` | `[-3057.450, 7356.292]` | `(0.021, 0.000)` |
  | Split (`x`) | `[-2485.320, 8257.987]` | `[-2498.361, 8257.979]` | `(13.042, 0.009)` |

  El chequeo del rango exterior da `PASS` en los tres mapas porque los intervalos observados se solapan. En Lotus los extremos coinciden al redondear a tres decimales, pero no son idénticos en los datos (`0.002` unidades de diferencia en el mínimo); la mayor diferencia entre extremos es `13.042` unidades en Split. Esto describe solo el soporte exterior de esta muestra: no verifica los límites internos entre clusters ni demuestra que todas las fronteras de zona sean estables.

- **Tiempo hasta la planta y umbral de "temprano".** `scripts/check_patch_pooling.py` calcula `plant_occurred_at - live_start_at` para cada planta con posiciones y tiempos utilizables. Compara medianas y máximos, una permutación Monte Carlo por planta (20.000 iteraciones, semilla `20261211`) y una permutación exacta de medianas por serie:

  | Mapa | `10.x`: plantas / series | Mediana; máximo (s) | `13.x`: plantas / series | Mediana; máximo (s) | `p` por planta / por serie | Estado |
  |---|---:|---:|---:|---:|---:|---|
  | Lotus | `194 / 14` | `49.5025; 98.653` | `118 / 7` | `45.6565; 96.653` | `0.2700 / 0.9046` | `PASS` |
  | Haven | `152 / 10` | `46.9340; 96.124` | `56 / 4` | `51.6130; 97.521` | `0.6137 / 0.7852` | `PASS` |
  | Split | `34 / 2` | `63.6880; 96.182` | `54 / 4` | `47.9285; 101.655` | `0.1159 / 0.1333` | `WARN` |

  `PASS` significa que estos tests no detectaron un desplazamiento con `p < 0.05` y que hay al menos tres series por grupo; `WARN` significa que algún grupo tiene menos de tres series o que las permutaciones por planta y por serie discrepan; `FAIL` significa que la permutación exacta por serie da `p < 0.05`. Estos estados no constituyen una prueba de equivalencia ni demuestran que el reloj del juego no haya cambiado. Split queda en `WARN`: solo hay dos series tempranas, cuatro tardías y la composición de equipos cambia entre ventanas. Los `p` son diagnósticos exploratorios, no una atribución causal al parche.

  La nota anterior de Lotus registró medianas `49.97s` y `45.97s`, pero no dejó asentado el método que las produjo. Este script devuelve `49.5025s` y `45.6565s` con el cálculo explícito descrito arriba; no se presenta como reproducción exacta de los valores históricos.

**Lo que esto NO verifica:** que los límites internos de cada cluster sean iguales entre parches; que el *meta* táctico (agentes, preferencias de sitio o equipos) no haya cambiado; ni que los umbrales de `54s`/`58s` sean válidos para parches futuros. Las ventanas son observacionales y confunden parche con composición de equipos; en particular, `WARN` en Split no permite concluir que el reloj cambió ni que permaneció igual.

---

## 10. KNOWN_LIMITATIONS

1. **Volatilidad.** Agentes, mapas y armas cambian con cada parche. Los datos de juego de este documento valen al 30 de noviembre de 2026.
2. **Reglas del juego desde conocimiento general.** La estructura de rondas, mitades y prórroga (§3.1) y el vocabulario táctico (§3.6 y §4.1) se describen desde conocimiento general, sin verificación en esta sesión. Están marcados **M**.
3. **Número de agentes.** No se verificó el nombre del agente 30 que menciona una fuente de octubre de 2026.
4. **Grupo de mapas del Acto 6** confirmado por una sola fuente.
5. **Política de Riot.** La lectura de §6 es una interpretación, no una opinión legal.
6. **Acceso parcial a los datos, desde el 2026-12-08.** §9.1 se midió contra los archivos GRID reales de Cloud9 y Cloud9 GC (28 series). El resto del documento, salvo lo citado en §9.1, sigue sin medirse contra los archivos; las descripciones de esquema para otros equipos o para LoL todavía vienen del README del *starter*.
7. **Sin acceso al contenido de `docs/investigacion/` del repo NIVEN** durante esta sesión. Puede haber superposición.
8. **Proyectos de la primera edición:** se leyeron las páginas de Devpost de Spector y C9 StratOS. Del resto solo se vio la descripción en resultados de búsqueda.

---

## 11. Referencias

**Hackathon y datos**
- Cloud9 x JetBrains: Sky's The Limit Hackathon 2026 (Devpost). https://cloud9.devpost.com/
- Repositorio *starter* GRID. https://github.com/cloud9esports/stl-hackathon-2026-grid-starter
- JetBrains Blog (2026-04-16). Sky's the Limit Hackathon: 180 projects connecting developers and esports. https://blog.jetbrains.com/blog/2026/04/16/sky-s-the-limit-hackathon-180-projects-connecting-developers-and-esports/
- JetBrains Blog (2025-12-09). Sky's the Limit: The Cloud9 × JetBrains global hackathon is live. https://blog.jetbrains.com/blog/2025/12/09/sky-s-the-limit-the-cloud9-jetbrains-global-hackathon-is-live/
- Spector (Devpost). https://devpost.com/software/spector-a-valorant-and-league-of-legends-scouting-tool
- C9 StratOS (Devpost). https://devpost.com/software/c9-stratos

**Cloud9 y VCT**
- Sheep Esports: plantel de Cloud9 para la VCT Américas 2026. https://www.sheepesports.com/articles/valorant-cloud9-completed-vct-americas-2026-roster/en
- THESPIKE.GG: Cloud9 pierde su plaza de partner para 2027. https://www.thespike.gg/valorant/news/cloud9-loses-vct-partnership-spot-for-2027-season/9054
- THESPIKE.GG: plantel de Cloud9 para 2027. https://www.thespike.gg/valorant/news/cloud9-unveils-its-valorant-roster-for-the-vct-2027-season/9201
- games.gg: Cloud9 suma a alym, Derrek y nightz. https://games.gg/news/cloud9-valorant-2027-roster-alym-derrek-nightz/
- Talkesport: equipos partner de la VCT 2027–2028. https://www.talkesport.com/news/valorant/vct-partner-teams-2027-2028/
- Riot Games: No guaranteed paths, inside the new VCT 2027. https://playvalorant.com/en-gb/news/no-guaranteed-paths-inside-the-new-vct-2027/
- Insider Gaming: cómo funciona el circuito abierto de la VCT 2027. https://insider-gaming.com/riot-games-reveals-how-vct-2027-open-circuit-will-work/
- pley.gg: equipos partner 2027–2028. https://pley.gg/?p=64256
- THESPIKE.GG: v1c tras la eliminación de Cloud9. https://www.thespike.gg/valorant/news/v1c-after-cloud9-s-elimination-maybe-collectively-we-just-don-t-work-great-together/8627

**Game Changers**
- THESPIKE.GG: Cloud9 ficha al plantel GC de Ghost Gaming. https://www.thespike.gg/valorant/news/cloud9-signs-ghost-gaming-game-changers-roster/8355
- THESPIKE.GG: KRÜ Blaze, campeonas del Game Changers Championship 2026. https://www.thespike.gg/valorant/news/kru-blaze-crowned-valorant-game-changers-championship-2026-champions/9159
- Strafe: KRÜ Blaze vence a Gentle Mates. https://www.strafe.com/news/read/kru-blaze-defeat-gentle-mates-to-win-game-changers-championship-2026/
- Insider Gaming: KRÜ Blaze gana el campeonato 2026. https://insider-gaming.com/kru-blaze-wins-valorant-game-changers-championship-2026/

**Juego**
- Turbosmurfs: guía de economía verificada contra el parche 13.06. https://turbosmurfs.gg/?p=8434
- Dignitas: guía de economía de VALORANT. https://dignitas.gg/articles/a-detailed-valorant-economy-guide
- Riot Games: notas del parche 1.09 (Operator). https://playvalorant.com/en-gb/news/game-updates/valorant-patch-notes-1-09/
- dodge.gg: guía del Operator 2026. https://www.dodge.gg/news/valorant/operator-weapon-guide-2026
- Hotspawn: guía de armas con la Bandit. https://www.hotspawn.com/?p=167957
- Strafe: todos los agentes de VALORANT (2026). https://www.strafe.com/articles/read/all-valorant-agents-released-to-date/
- Strafe: roles de agentes (actualizado al 20/10/2026). https://www.strafe.com/articles/read/valorant-agent-roles-guide/
- Strafe: grupo de mapas del Acto 6 de V26. https://www.strafe.com/articles/read/valorant-active-map-pool/
- Strafe: Fracture y Lotus vuelven en el Acto 2 de V26. https://www.strafe.com/news/read/fracture-and-lotus-rejoin-valorant-map-pool-for-v26-act-2/
- Fragster: Breeze reemplaza a Sunset en el Acto 1 de V26. https://www.fragster.com/valorant-season-26-act-1-map-pool-update-breeze-replaces-sunset/
- THESPIKE.GG: estadísticas de mapas de la Stage 1 de 2026. https://www.thespike.gg/valorant/news/vct-2026-stage-1-map-stats-how-each-region-approached-the-map-pool-differently/8159
- Beebom: Summit, el nuevo mapa con muros reactivos. https://beebom.com/valorants-new-map-summit-with-reactive-walls-revealed-at-masters-london-2026/
- THESPIKE.GG: Omen domina Champions 2026. https://www.thespike.gg/valorant/news/the-shadow-king-of-vct-omen-continues-to-dominate-at-valorant-champions-2026/9077
- THESPIKE.GG: mapas más elegidos en Champions Shanghái 2026. https://www.thespike.gg/valorant/news/most-picked-maps-of-valorant-champions-shanghai-2026-which-battlegrounds-dominated-the-tournament/9072
- THESPIKE.GG: jugadores más flexibles en Champions Shanghái. https://www.thespike.gg/valorant/news/most-flexible-players-and-biggest-one-tricks-at-valorant-champions-shanghai/8901

**Cuerpo técnico**
- THESPIKE.GG: entrevista con el analista slow. https://www.thespike.gg/valorant/news/interview-with-slow-thespike-gg/2328
- Upcomer: el rol del analista en VALORANT. https://upcomer.com/brainiacs-unite-understanding-the-role-of-an-analyst-in-valorant/

**Política**
- Riot Developer Portal: política de la API de VALORANT. https://support-developer.riotgames.com/hc/en-us/articles/22698769097107-VALORANT
- Riot Developer Portal: documentación de VALORANT. https://developer.riotgames.com/docs/valorant
