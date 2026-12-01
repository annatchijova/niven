*Español · [English](agentes-roles-y-percepcion_EN.md)*

# Agentes, roles y percepción: por qué el juego es como es y qué cree la gente

**Proyecto:** NIVEN — investigación de dominio, fase de concepto
**Documento:** 03 (profundiza el 02)
**Fecha:** 2026-11-30
**Autoría:** pregunta, alcance y decisiones de Anna Tchijova; redacción de Claude (Anthropic).

---

## 0. Estatus y leyenda

Se usa la misma leyenda que en los documentos 01 y 02: **A/M/B** para la confianza y **D/I** para lo documentado frente a lo inferido. Hay una regla adicional para este documento:

> **Fuentes de opinión.** Reddit, VLR.gg y otros foros se citan como *evidencia de que una opinión existe y circula*, no como evidencia de que sea mayoritaria ni de que sea cierta. Ninguna de estas fuentes es una muestra representativa.

### Preguntas que responde

1. ¿Por qué cinco jugadores por equipo, y por qué cuatro roles?
2. ¿Cómo se complementan los roles, según el diseño y según la práctica?
3. ¿Qué agentes prefiere la gente, y en qué se diferencian las elecciones de los jugadores de las del juego profesional?
4. ¿Qué opina la comunidad sobre cada agente: a quiénes quiere, a quiénes odia, qué estereotipos circulan?
5. ¿Qué personajes tienen la identidad narrativa más desarrollada?
6. ¿Qué de todo esto le sirve a NIVEN?

---

## 1. ¿Por qué cinco?

### 1.1 Lo que Riot dijo y lo que no dijo

No encontré ninguna declaración primaria de Riot que justifique el 5v5 del modo principal [A, sobre la ausencia en las fuentes revisadas]. Lo que sí está documentado es esto:

- **Herencia del género.** El director original del juego, Joe Ziegler, contó que el equipo se inspiró sobre todo en *shooters* tácticos viejos como Counter-Strike 1.6 y Rainbow Six: Rogue Spear [A, D]. El formato de cinco por equipo viene de esa tradición. El juego se describe a sí mismo como un *shooter* táctico 5v5 basado en personajes [A, D].
- **Se probaron otros tamaños.** Riot prototipó modos de 3v3 y de 7v7 [A, D]. Sobre el 7v7 de un modo alternativo, un desarrollador comentó que a algunos jugadores les gustó, pero que resultó demasiado complicado para lanzarlo [A, D]. La razón concreta que dieron para quedarse con 5v5 en ese modo fue el tamaño de los grupos: el cliente permite grupos de hasta cinco, así que un equipo de siete obligaba a mezclar desconocidos, y cambiarlo requería mucho trabajo del cliente [A, D].

Lectura **[I]**: el cinco no surge de un argumento de diseño propio de VALORANT. Es una restricción heredada que el diseño posterior (roles, economía, mapas) fue llenando. Esto importa porque muchas "razones" que circulan en la comunidad son racionalizaciones *a posteriori*.

### 1.2 Por qué cinco funciona (argumento propio, no de Riot)

Estas son inferencias **[I, B]** a partir del diseño documentado:

- **Cuatro funciones y un comodín.** Con cuatro roles y cinco plazas, una composición equilibrada cubre las cuatro funciones y deja un lugar libre para adaptarse al mapa [M, D: es la regla práctica que repite la comunidad]. Con cuatro jugadores no habría comodín; con seis, el comodín dejaría de ser una decisión estratégica y pasaría a ser redundancia.
- **Presupuesto de utilidad del equipo.** Un analista de la escena describió los agentes y su utilidad como un único presupuesto de poder del equipo, del que cada composición tiene más o menos [A, D: Anderzz]. El tamaño del equipo fija el techo de ese presupuesto. El parche 11.08 recortó la utilidad de casi todos los agentes precisamente porque el presupuesto total competía con el tiroteo [A, D].
- **Carga de coordinación.** La coordinación implícita entre jugadores (documento 01, §3.14) se vuelve más difícil a medida que crece el equipo. Riot descartó el 7v7 por complejidad. El cinco parece un punto de equilibrio práctico, pero no encontré una medición que lo demuestre.

### 1.3 Los otros "cinco" y "cuatro" del juego

- **Cuatro habilidades por agente:** tres propias y una definitiva [M, D].
- **Cinco agentes por rol como objetivo de plantel.** Un desarrollador de Riot dijo en Reddit que un plantel de 50 a 60 agentes le parecía adecuado, unos cinco por rol según sus palabras. La meta era que el draft funcionara como en Dota 2: cada pieza única, y si se prohíbe la favorita, que otras puedan cumplir la misma función estratégica [M, D: reportado por Sportskeeda; no figura la fecha exacta]. Hoy hay 30 agentes jugables, así que estamos a mitad de camino de esa cifra.
- **Cinco agentes gratis al empezar.** Las cuentas nuevas arrancan con cinco agentes desbloqueados que cubren los cuatro roles [A, D]. Esto sesga los datos: Riot reconoció que la presencia de Sage en las partidas estaba inflada en parte porque era uno de esos cinco agentes gratuitos [A, D].

---

## 2. ¿Por qué cuatro roles y cómo se complementan?

### 2.1 El ciclo que los roles sirven

En 2020, el diseñador David Cole describió el ciclo táctico que el balance debe proteger: **información → plan → ejecución**, y vuelta a empezar [A, D]. Cada fase tiene que ofrecer decisiones con sentido en todos los niveles de habilidad [A, D].

Correspondencia **[I]** entre el ciclo y los roles:

| Fase del ciclo (Riot) | Rol que la sirve | Mecanismo |
|---|---|---|
| Información | **Iniciador** | Reconocimiento, revelaciones |
| Información (defensa) | **Centinela** | Trampas y alarmas que avisan |
| Plan | **Controlador** | Decide dónde se puede ver y dónde no |
| Ejecución | **Duelista** | Toma el espacio y gana los duelos |
| Sostener lo ganado | **Centinela** | Ancla y cubre flancos |

Riot no publicó esta tabla. Es una lectura que hace explícito que los roles son las fases del ciclo táctico repartidas entre personas.

### 2.2 Cómo diseña Riot un agente

- **Proceso DNA.** Un diseñador de juego, un guionista narrativo y un artista conceptual parten de una semilla, que puede ser un objetivo de diseño, de narrativa o de diversidad [A, D]. Ejemplos de semilla: otro Radiante, otro duelista, o una región del mundo representada por alguien que vive ahí [A, D].
- **Se parte de los jugadores.** Ryan "Morello" Scott, diseñador principal de personajes, explicó que el equipo imagina a ciertos jugadores y diseña agentes que los atraigan al juego. Después evalúa qué estrategias nuevas aportaría cada agente al juego competitivo [A, D]. Dijo explícitamente que la salud del ecosistema competitivo importa más [A, D].
- **Huecos en la experiencia.** Para Clove, el diseñador Dan Hardison explicó que buscan huecos en la experiencia del jugador. Detectaron que a los controladores agresivos les faltaban opciones y diseñaron a Clove alrededor de estar dispuesto a sacrificarse para ganar peleas [A, D].
- **Sinergia obligada.** Sobre Killjoy, Morello señaló que su torreta o su Nanoswarm por sí solos hacen poco si el equipo no los aprovecha [A, D]. Es diseño deliberado de complementariedad: el agente rinde con el equipo, no solo.
- **Duración.** Un agente nuevo lleva entre 10 y 14 meses de diseño [A, D].

### 2.3 Restricciones de diseño con consecuencias analíticas

- **Movilidad limitada para mantener la conducta predecible.** Ryan Cousart explicó que el espacio de diseño de la movilidad siempre fue limitado, porque rompe la consistencia, y que es importante poder predecir el movimiento [A, D]. Con Neon, querían que los rivales todavía pudieran predecir algunas de sus intenciones [A, D].
  **[I]** Esto es central para NIVEN: Riot diseña el juego para que la intención sea legible a partir del movimiento. La inferencia de objetivos por rutas (documento 01, §3.3) es viable *por diseño*. Y los agentes de alta movilidad (Jett, Neon, Raze y la nueva Hush) son justamente los puntos donde esa legibilidad está menos garantizada.
- **Nitidez (*sharpness*).** Riot evalúa si cada agente tiene fortalezas y debilidades claramente definidas respecto de sus pares [A, D]. Un agente que no cumple los principios de diseño puede recibir cambios aunque los datos no muestren un problema inmediato [A, D].
- **El arma es la protagonista.** Ziegler dijo que quieren que el arma sea la estrella y que, en el 80% de las interacciones, sea la forma decisiva de terminar un enfrentamiento [A, D].
- **El parche 11.08 (octubre de 2025)** reforzó esa línea con el ajuste de agentes más amplio de la historia del juego. Buscaba reforzar lo que Riot llama el "diálogo competitivo", el intercambio ronda a ronda entre atacantes y defensores [A, D]. Según la explicación, el uso de utilidad sin coordinación a veces igualaba el impacto de las jugadas coordinadas [A, D].

### 2.4 Cómo se complementan en la práctica profesional

**Los roles oficiales no coinciden con los roles funcionales.** Un estudio aplicó agrupamiento jerárquico a composiciones profesionales en Haven durante la VCT 2022 [A, D: Zhou, arXiv 2502.01250]:

- Los roles aparecen en los datos: Astra, Omen y Brimstone forman un grupo, y Chamber, Killjoy y Cypher otro [A, D].
- Pero **Viper y Sage quedan juntas** (control de espacio), aunque oficialmente una es controladora y la otra centinela [A, D].
- Los duelistas se dividen en dos grupos: Phoenix y Reyna por un lado, y **Jett, Neon y Raze** por otro, como grupo agresivo de alta movilidad [A, D].
- Yoru, Sova y Fade aparecen como casos aislados [A, D].
- El autor aclara que el método no establece umbrales de balance [A, D].

**[I]** Para perfilar, la etiqueta oficial del rol es una aproximación gruesa. El perfil útil es funcional y se deriva de los datos.

**La composición real del juego profesional:**

- **Omen** fue el agente más elegido en Champions 2026, con un 62,74% de *pick rate*, y estuvo en las cinco composiciones más jugadas [A, D]. En la Stage 2 de 2026 tuvo un 64,31% promedio mundial [A, D]. En 2025 no bajó del 74% en el Pacífico y llegó al 86% en China [A, D].
- **Doble controlador:** fue un patrón común en 2025, con Viper acompañando a Omen [A, D]. En Champions 2025 la tendencia se movió hacia composiciones con más controladores y duelistas [M, D].
- **Neon** pasó del 17,45% en 2024 al 52,36% en Champions 2026 [A, D].
- **Opiniones de profesionales sobre los controladores.** Un asistente técnico de Karmine Corp dijo que los controladores que se usan en el competitivo rinden más por volumen de utilidad [A, D]. Un jugador de TYLOO dijo que al armar composiciones casi siempre son Omen, Astra, Viper o Clove [A, D]. Miks, el controlador de 2026, fue elegido una sola vez en la Stage 2 [A, D]. FrosT dijo que Miks sirve para mostrar creatividad [A, D].

---

## 3. ¿Qué prefiere la gente?

### 3.1 Clasificatorias frente a juego profesional

Las cifras de *pick rate* varían mucho según el sitio, porque cada uno las define distinto: por jugador, por partida, por equipo, con o sin filtro de rango. Solo son comparables dentro de una misma fuente.

| Fuente y filtro | Más elegidos |
|---|---|
| Dot Esports, todos los rangos, 4 de noviembre de 2026 | Clove 9,5%, Jett 8,9%, Reyna 8,8%, Chamber 8,3%, Sage 6,7% [A, D] |
| Valorant-spind sobre valking.gg, Platino o más, parche 13.10 | Chamber 30,4%, Clove 24,6%, Jett 19,4%, Reyna y Hush 17,8% [M, D] |
| Radiante, agosto de 2026 | Jett 19,8%, el agente más elegido del juego en ese rango [M, D] |
| Champions 2026 (profesional) | Omen 62,74%, Neon 52,36% [A, D] |

**La brecha profesional–clasificatoria.** La misma fuente muestra a Omen en el 77% de las composiciones de Champions 2026, pero con un 8,4% en clasificatorias de Platino o más [M, D]. Un usuario de VLR lo resumió así: Omen sería "el anti-Clove", un agente para el juego profesional que en clasificatorias no rinde [M, D, opinión].

**[I] Interpretación.** Los jugadores comunes eligen agentes que rinden en solitario: Clove (que puede seguir peleando después de morir), Jett y Reyna (autosuficientes). Los profesionales eligen agentes que rinden en coordinación (Omen). Riot lo documentó ya en 2022: KAY/O era de los más débiles en clasificatorias en todos los rangos, pero una elección prioritaria en el juego profesional [A, D].

### 3.2 Lo que cree la gente frente a lo que dicen los datos

Riot publicó contrastes explícitos entre percepción y datos [A, D: *State of the Agents*, septiembre de 2022]:

| Agente | Datos de Riot | Percepción de los jugadores |
|---|---|---|
| Brimstone | Entre los de mayor tasa de victoria en rangos altos | El triple de jugadores lo considera demasiado débil que demasiado fuerte |
| Sage | Una de las mejores en todos los niveles de clasificatoria | Cuarta más débil, según los jugadores |
| KAY/O | Débil en clasificatorias, prioritario en el juego profesional | Las encuestas no lo ven débil |
| Phoenix | Tercero más fuerte en partidas en solitario de rango alto | Sin dato |

Riot usa cuatro lentes para el balance: tasas de victoria y de elección en partidas en solitario, percepción de los jugadores (sobre todo encuestas, además de redes), juego profesional y principios de diseño [A, D].

**Un detalle metodológico con consecuencias.** En VALORANT puede haber el mismo agente en los dos equipos. Por eso Riot no usa la tasa de victoria simple: un agente elegido en casi todas las partidas se acercaría al 50% porque cada vez que gana también pierde. Usa la tasa de victoria *sin espejo*, que excluye esas partidas [A, D]. Riot también encontró una diferencia enorme de presencia y de tasa de victoria entre las partidas profesionales y las de rango Radiante [A, D].

### 3.3 Lo que más se jugó

- Según Riot, Reyna fue el agente más jugado de 2022, por encima de lo que esperaba la comunidad, que apostaba por Chamber [A, D].
- En 2026 el plantel se amplió con Miks (marzo) y Hush (octubre), la novena duelista [A, D]. Hush es el agente 31 de la numeración de Riot: el número 8 nunca se asignó [A, D].

---

## 4. Qué opina la comunidad

### 4.1 Reyna: el caso más polarizante

- Un hilo de Reddit sostuvo que Reyna es "poco saludable" para el juego, porque convierte las partidas en un *deathmatch* tóxico: o domina o rinde muy mal [A, D, opinión].
- Hay consenso en la comunidad, según la prensa especializada, sobre la idea de que Reyna no enseña los sistemas y estrategias que sí enseñan otros roles [M, D].
- Se la asocia con jugadores que bloquean el agente al instante y con *smurfs* en rangos bajos [A, D, opinión].
- Al mismo tiempo, una parte de la comunidad la describe como S-tier desde el rango más bajo hasta el más alto [M, D].

**[I]** Reyna concentra la tensión del diseño entre lo individual y lo colectivo. Que haya sido el agente más jugado de 2022 y a la vez el más odiado muestra que la preferencia de uso y la preferencia como compañero son variables distintas.

### 4.2 Jett: ícono y estereotipo

- En los mismos hilos sobre toxicidad se suma Jett a Reyna; un comentario lo resumió como Reyna y Jett, y después una gran distancia con el resto [A, D, opinión].
- Al principio de la beta, *streamers* consideraban a Jett egoísta y poco viable. Después se convirtió en el agente más elegido en eventos internacionales [M, D].
- Hay una tesis de grado de la Universidad de Uppsala dedicada específicamente a por qué los profesionales eligen a Jett [M, D: solo se pudo leer el resumen].

### 4.3 Los "odiados" y los "molestos"

- En hilos de Reddit, Iso, Reyna y Neon aparecieron arriba en la lista de los más odiados [M, D, opinión]. Cypher y Killjoy aparecen como "los más molestos", sobre todo por las trampas [M, D, opinión].
- Sobre el parche 11.08, la reacción se dividió. Un jugador escribió que, si quisiera concentrarse solo en tirar, jugaría Counter-Strike [A, D, opinión]. Algunos profesionales, entre ellos TenZ, reaccionaron bien [M, D]. Otros advirtieron que quitar la utilidad que se recarga podía dañar la identidad estratégica del juego [A, D].

### 4.4 Representación

- La comunidad académica estudió a Clove como personaje no binario: un análisis crítico multimodal de su tráiler y del artículo que lo acompaña [A, D].
- Una tesis de la Universidad de Jyväskylä estudia la construcción de identidad lingüística de los personajes. Su autora cuenta lo que significó verse representada en un personaje turco [M, D].
- Un trabajo de Aalborg señala que el plantel original rompía con el perfil típico: nueve de los 18 personajes eran mujeres y cada uno representaba una nacionalidad distinta [M, D].
- Una tesis de Texas Tech estudia la discriminación de género percibida por jugadoras de VALORANT, vinculada al chat de voz [M, D].

**[I] Hueco relevante para NIVEN.** No encontré datos públicos sobre preferencias de agentes en Game Changers comparadas con el circuito principal. Eso se puede medir directamente con los datos GRID, que cubren Game Changers 2025–2026.

---

## 5. Los personajes más perfilados narrativamente

La narrativa se reveló en fragmentos: cinemáticas, cosméticos y frases de los agentes [A, D].

- **Los fundadores:** Brimstone y Viper son los números 1 y 2 del Protocolo VALORANT, ambos humanos y estadounidenses [A, D]. Omen es el número 3 [A, D].
- **Omen** es el personaje más trabajado como misterio. Fue un enigma hasta una cinemática de 2024 que explicó parte de la historia de los fundadores [A, D]. Se lo describe como cínico, sombrío y de humor oscuro [A, D].
- **Kingdom:** Brimstone, Viper, Omen y Killjoy trabajaron para esa corporación, que controla la radianita [A, D].
- **Viper** tiene relaciones abiertas con Omen, Sage y Reyna (una animosidad con esta última) que la narrativa no resolvió [M, D].
- **Tierra Espejo:** cada partida enfrenta a un agente con su doble de la otra Tierra. Los atacantes vienen de Omega y los defensores de Alpha [M, D].
- **El agente 8** sigue sin asignar [A, D].

**[I]** La coincidencia más llamativa: los personajes con más narrativa (Omen, Viper, Brimstone) son controladores, y Omen es a la vez el personaje más misterioso y el agente más elegido en el juego profesional. No tengo evidencia de que una cosa cause la otra. Es una coincidencia para anotar, no una conclusión.

---

## 6. Qué le sirve de todo esto a NIVEN

Todo lo que sigue es **[I]**.

1. **La brecha entre percepción y datos es un fenómeno de teoría de la mente.** Riot documenta que los jugadores tienen creencias sistemáticamente erróneas sobre la fuerza de los agentes. Un rival también tiene creencias sobre nosotros que pueden estar equivocadas de manera sistemática. La contrainteligencia de NIVEN no tiene que modelar solo lo que revelamos, sino lo que el rival probablemente *cree* a partir de eso. Este documento aporta el primer argumento empírico de que esas creencias se equivocan de forma predecible.
2. **Usar la tasa de victoria sin espejo.** NIVEN debería adoptar el método de Riot. Aplica a mapas y a estados económicos, no solo a agentes.
3. **Perfilar por función y no por etiqueta.** El agrupamiento de composiciones de Zhou muestra que los roles oficiales no describen bien lo que hace un agente en una composición.
4. **La información está en el desvío, no en la constante.** Si Omen aparece en dos de cada tres composiciones, que un equipo lo elija no informa nada. Lo que revela el plan es el quinto agente, el comodín, y cualquier desvío del patrón dominante. Esta es una hipótesis medible con los datos de draft de GRID.
5. **Legibilidad por diseño.** Riot restringe la movilidad para que el movimiento sea predecible. Es una premisa a favor del reconocedor de rutas, con una excepción medible: los duelistas de alta movilidad deberían tener un índice de exposición más alto (más tardío). Esta es la hipótesis H6, que se suma a las del documento 01.
6. **Los *mains* y los *one-tricks* son señales de predictibilidad.** Un jugador concentrado en un solo agente es más predecible en la composición, pero no necesariamente en el plan. Conviene separar ambas cosas en el perfil.
7. **Game Changers como terreno propio.** No hay análisis públicos de preferencias en Game Changers. NIVEN puede producir el primero con datos GRID, y eso tiene valor directo para Cloud9 GC.

---

## 7. KNOWN_LIMITATIONS

1. **El 5v5 del modo principal no tiene una justificación primaria de Riot** en las fuentes revisadas. La sección 1.2 es argumentación propia.
2. **Las cifras de *pick rate* no son comparables entre fuentes**, porque cada sitio usa definiciones y filtros distintos. Varias fuentes de terceros se citan sin auditar su metodología.
3. **La opinión de foros no es representativa.** Reddit y VLR muestran que una opinión existe, no cuán extendida está. Las encuestas de Riot, que sí serían representativas, no son públicas.
4. **Los contrastes entre percepción y datos de Riot son de 2022.** No encontré una publicación equivalente más reciente.
5. **La declaración de "cinco por rol"** llega por un medio secundario, sin fecha exacta ni enlace al comentario original verificado.
6. **Las tesis académicas** (Uppsala, Jyväskylä, Aalborg y Texas Tech) se citan por su resumen o por extractos. No se leyeron completas.
7. **No hay datos de preferencias de Game Changers** frente al circuito principal.

---

## 8. Referencias

**Riot Games (fuentes primarias)**
- Cole, D. (2020-06-26). How we balance VALORANT. https://playvalorant.com/en-us/news/dev/how-we-balance-valorant/
- Chang, B. y Palm, C. Trust the balance process: Data and insights. https://playvalorant.com/en-sg/news/dev/trust-the-balance-process-data-and-insights
- Goscicki, J. et al. (2022-09). State of the Agents – Sept. 2022. https://playvalorant.com/en-us/news/dev/state-of-the-agents-sept-2022/
- Co-Developing Neon & Zeri. https://playvalorant.com/en-us/news/dev/co-developing-neon-zeri/
- VALORANT Patch Notes 11.08. https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-11-08/
- VALORANT Patch Notes 13.09. https://playvalorant.com/en-us/news/game-updates/valorant-patch-notes-1309

**Entrevistas y declaraciones de desarrolladores (vía prensa)**
- Dexerto: los desarrolladores de Valorant y los modos 3v3 y 7v7. https://www.dexerto.com/valorant/valorant-devs-plans-new-modes-3v3-7v7-shorter-games-1517350/
- Talkesport: qué separa a VALORANT de CS:GO y Overwatch (Ziegler, Donlon). https://www.talkesport.com/news/riot-devs-talk-about-what-separates-valorant-from-csgo-and-overwatch/
- IOL / The Washington Post: Ziegler, un año después. https://www.iol.co.za/technology/gaming/one-year-in-valorant-is-changing-the-game-and-eyeing-new-platforms-2593489f-feea-4095-81e0-764f3e7ce54b
- ONE Esports: Morello sobre los agentes futuros. https://www.oneesports.gg/valorant/riot-on-future-valorant-agents-what-we-introduce-is-going-to-be-disruptive/
- ONE Esports: el diseño de Neon. https://www.oneesports.gg/valorant/valorant-agent-design-neon-riot-games/
- Beebom: entrevista con Dan Hardison sobre Clove. https://beebom.com/exclusive-riot-dev-interview-clove-new-valorant-agent-design-gameplay/
- Sportskeeda: cinco agentes por rol e inspiración en Dota 2. https://sportskeeda.com/esports/valorant-as-agent-design-takes-inspiration-dota-2-riot-set-launch-5-agents-per-role
- GamingBible: tasas de victoria frente a percepción (2022). https://gamingbible.com/news/valorant-devs-reveal-agents-highest-win-rates-20220914

**Datos de elección**
- Dot Esports: tasas de elección en clasificatorias. https://dotesports.com/valorant/news/all-valorant-agent-pick-rates-in-ranked
- Valorant-spind: tasas de elección profesionales frente a clasificatorias. https://www.valorant-spind.de/en/valorant-agenten-pickrates.html
- Turbosmurfs: agentes femeninos y tasas de elección. https://turbosmurfs.gg/article/valorant-female-agents
- THESPIKE.GG: Omen en Champions 2026. https://www.thespike.gg/valorant/news/the-shadow-king-of-vct-omen-continues-to-dominate-at-valorant-champions-2026/9077
- THESPIKE.GG: por qué Miks no entró al meta competitivo. https://www.thespike.gg/valorant/news/a-flower-that-never-bloomed-why-miks-never-found-his-place-in-the-competitive-meta/8836
- Sheep Esports: Omen, Viper y Sova en la Stage 2 de 2025. https://www.sheepesports.com/articles/valorant-omen-viper-and-sova-dominate-stage-2-ahead-of-champions-paris-2025/en
- The Loadout: Reyna, el agente más jugado de 2022. https://www.theloadout.com/valorant/riot-reveals-2022s-most-played-agent
- VLR.gg: hilo sobre Omen. https://www.vlr.gg/post/5084838/omen
- VLR.gg: Anderzz sobre el parche 11.08. https://www.vlr.gg/post/5759992/anderzz-on-patch-11-08-anxiety-around-lack-of-gun-changes

**Opinión de la comunidad**
- Dexerto: Reyna "poco saludable". https://dexerto.com/valorant/valorant-players-claim-reyna-is-unhealthy-for-first-person-shooter-2321026
- Dot Esports: los agentes de los compañeros más tóxicos. https://dotesports.com/valorant/news/valorant-players-agree-their-most-toxic-teammates-main-these-2-agents
- Dot Esports: Reyna como fracaso de diseño. https://dotesports.com/?p=1245335
- ZLeague: los agentes más odiados. https://www.zleague.gg/theportal/valorant-agents-who-the-community-really-hates/
- Sportskeeda: el agente "más molesto". https://sportskeeda.com/valorant/valorant-fans-share-most-annoying-agent-present-in-game
- Sportskeeda: reacción al parche 11.08. https://widgets.sportskeeda.com/valorant/how-touch-dev-team-valorant-patch-11-08-leaves-fans-fuming
- Dot Esports: los desarrolladores sobre los rumores del 11.08. https://dotesports.com/valorant/news/valorant-devs-address-patch-11-08-rumors

**Académicas**
- Zhou, H. Beyond win rates: A clustering-based approach to character balance analysis in team-based games. https://arxiv.org/abs/2502.01250
- Decoding non-binary identity expression in VALORANT (Clove). https://www.atlantis-press.com/proceedings/irole-25/126023517
- Why do professional esports players choose characters… (Jett), Universidad de Uppsala. https://uu.diva-portal.org/smash/get/diva2:1976395/FULLTEXT01.pdf
- Character identity construction through language in VALORANT, Universidad de Jyväskylä. https://jyx.jyu.fi/bitstreams/a8f8fd22-81a8-484d-bfed-9045064c504c/download
- Ghazzawi, M. (2023). We are VALORANT! We are Fighters!, Texas Tech. https://ttu-ir.tdl.org/bitstreams/6065468e-f7ee-48fa-92ae-88cd2e829d0e/download
- Where are all the female pros?, Universidad de Aalborg. https://projekter.aau.dk/projekter/files/473808580/final_draft_igen.pdf

**Narrativa**
- Red Bull: lore e historias de los agentes. https://www.redbull.com/us-en/the-lore-and-character-backstories-of-valorant-agents
- Dot Esports: la narrativa de VALORANT. https://dotesports.com/?p=780965
- Hotspawn: la narrativa explicada. https://www.hotspawn.com/valorant/guide/valorant-lore-explained
