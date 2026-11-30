*Español · [English](fundamentos-del-juego_EN.md)*

# Fundamentos del juego: dinámica, objetivos y 5 agentes representativos

Primera pasada de investigación de dominio — capas reglamentaria y mecánica de las seis que propone niven.md (reglamentaria, mecánica, empírica, discursiva, estratégica, epistemológica). Sin esta base, ningún concepto de teoría de juegos de `mapeo-conceptos-investigaciones.md` es operacionalizable: no se puede medir el costo de una señal sin saber qué cuesta una habilidad, ni hablar de "juego repetido" sin saber cuántas rondas tiene una partida.

Fuentes: `wiki.playvalorant.com` (páginas de Agentes, Jett, Yoru, Omen, Sova, Cypher, Spike, Credits) y una búsqueda web para timer de ronda/fase de compra/formato de partida, verificadas contra el juego en su estado actual (no contra memoria de entrenamiento del modelo, que puede estar desactualizada respecto de parches posteriores a enero de 2026).

---

## Parte 1 — Dinámica y objetivos del juego

**Condición de victoria por partida.** Al mejor de 25 rondas (primero en llegar a 13). En empate 12-12 se juega tiempo extra: gana el primer equipo que quede dos rondas arriba del otro. Desde la ronda 25, cada jugador recibe 5.000 créditos fijos al inicio de cada ronda de tiempo extra, con 45 segundos para gastarlos.

**Swap de lado.** A mitad de partida (tras la ronda 12) los equipos intercambian rol de atacante/defensor.

**Ciclo de ronda.**
1. **Fase de compra:** 30 segundos en la mayoría de las rondas; 45 segundos en la primera ronda de cada mitad y en tiempo extra.
2. **Fase de acción:** hasta 100 segundos de reloj de ronda. Si se planta el Spike, el reloj de ronda se reemplaza por el contador de detonación del Spike (45 segundos).
3. **Resolución:** la ronda termina por una de las condiciones de abajo.

**El Spike.**
- Colocarlo tarda 4 segundos.
- Desactivarlo tarda 7 segundos corridos; si se interrumpe después de 3.5 segundos, ese progreso queda guardado (no se resetea a cero, solo retrocede al punto de guardado).
- Detona a los 45 segundos de haber sido plantado, salvo que se desactive antes.

**Condiciones de fin de ronda.**
- El equipo defensor elimina a todo el equipo atacante antes de que se plante el Spike → gana el equipo defensor.
- El Spike detona → gana el equipo atacante.
- El Spike se desactiva → gana el equipo defensor.
- Se agota el reloj de ronda sin que el Spike haya sido plantado → gana el equipo defensor.
- (Implícito, no confirmado en estas fuentes pero es la regla estándar conocida del juego): si el Spike ya fue plantado y el equipo atacante queda eliminado por completo, la ronda sigue — el conteo de detonación corre igual porque el objetivo ya no depende de que haya atacantes vivos. **Esto queda marcado como pendiente de confirmación directa en una fuente**, no como hecho verificado en esta pasada.

**Economía.**
- Créditos iniciales: 800 en la primera ronda de cada mitad.
- Victoria de ronda: 3.000 créditos.
- Derrota de ronda: 1.900 créditos; 2.400 en la segunda derrota consecutiva; 2.900 en la tercera o más.
- Excepción a la bonificación por derrota: si el atacante pierde sin haber plantado, o el defensor pierde después de que el Spike detonó, los sobrevivientes de esa ronda reciben solo 1.000 créditos (sin el bonus de racha).
- Por baja (kill): 200 créditos.
- Bonus por plantar el Spike (solo atacantes): 300 créditos.
- Tope máximo de créditos por jugador: 9.000.
- Los conceptos de **eco round** (comprar poco o nada para acumular créditos) y **force buy** (gastar todo pese a tener pocos créditos, apostando a un patrón de compra desigual del rival) no aparecen nombrados como términos oficiales en las fuentes consultadas, pero son una consecuencia directa y bien documentada por la comunidad de esta estructura de ganancia/pérdida — son candidatos directos a modelarse con el **juego de inspección** y las **estrategias mixtas** del documento de teoría de juegos, no conceptos que haya que inventar desde cero.

**Información disponible/oculta.** No se encontró en estas fuentes una especificación técnica completa de visión/sonido/minimapa (campo de visión exacto, rango de audio). Queda pendiente de una fuente más técnica (posiblemente la documentación de GRID, que sí tendría que especificar qué de esto es observable en los datos que va a usar NIVEN).

**Formato de competición.** 11 mapas en el pool general al momento de esta pasada (según la guía de principiantes); el pool competitivo activo rota y no se confirmó específicamente en esta pasada. Formatos Bo3/Bo5 son estructura estándar de torneo, no de una partida individual — no se profundizó acá, queda para la capa estratégica/empírica.

---

## Parte 2 — Los 4 roles funcionales y 5 agentes representativos

### Roles (fuente: wiki.playvalorant.com/en-us/Agents)

| Rol | Función declarada |
|---|---|
| **Duelist** | "fraggers autosuficientes que, mediante sus habilidades, buscan activamente el enfrentamiento directo y conseguir bajas." |
| **Controller** | "expertos en fragmentar territorio peligroso para preparar el terreno a su equipo." |
| **Initiator** | "desafían ángulos preparando a su equipo para entrar a terreno contestado y empujar a los defensores hacia afuera." |
| **Sentinel** | "expertos defensivos que pueden bloquear áreas y vigilar flancos, tanto en rondas de ataque como de defensa." |

### Jett — Duelista

| Habilidad | Tipo | Costo | Usos/cooldown | Qué hace |
|---|---|---|---|---|
| Drift (pasiva) | Pasiva | Gratis | Siempre activa | Mantener salto mientras cae para planear, reduciendo caída. |
| Cloudburst | Básica | 200 | 2 por ronda | Lanza una nube que forma una cortina de humo breve (2.5s) al tocar superficie; se puede dirigir con la mira. |
| Updraft | Básica | 150 | 1 por ronda | Impulso vertical instantáneo (0.6s). |
| Tailwind | Firma | Gratis | 1 por ronda, se resetea cada 2 bajas | Prepara un dash; al reactivar, se desplaza rápido hacia adelante o en la dirección de movimiento. |
| Blade Storm | Ultimate | 8 puntos | — | Cinco cuchillos arrojadizos de daño letal; cada baja recarga el set; disparo alternativo tira todos los que quedan. |

**Nota para NIVEN:** Tailwind (reseteo por bajas) es un candidato directo a **juego repetido con reputación** — un jugador que acumula bajas gana movilidad adicional, lo que cambia su perfil de riesgo/agresividad de forma medible ronda a ronda, no es solo narrativa de "está en racha". Sin conexión obvia con la taxonomía actual en el resto del kit (Cloudburst/Updraft son movilidad/utilidad estándar, no señalización).

### Yoru — Duelista

| Habilidad | Tipo | Costo | Usos/cooldown | Qué hace |
|---|---|---|---|---|
| Fakeout | Básica | 200 | 1 por ronda | Clon destructible (150 HP, dura 10s) que avanza solo o se puede colocar como marcador y activar después; si le disparan, enceguece 2s. |
| Blindside | Básica | 250 | 1 por ronda | Proyectil que, tras rebotar, explota y enceguece a quien lo esté mirando (1.5s de flash, 0.6s de demora de activación). |
| Gatecrash | Firma | 150 | 2 por ronda, se resetea cada 2 bajas | Baliza (20 HP, dura 20s) que se lanza o coloca; al reactivar, Yoru teletransporta hacia ella; también puede fingir el teletransporte sin moverse. |
| Dimensional Drift | Ultimate | 8 puntos | 10s de duración | Yoru se vuelve intangible e invisible; puede usar Gatecrash durante este estado. |

**Nota para NIVEN — la más fuerte de las cinco para esta pasada.** El kit entero de Yoru es, literalmente, infraestructura de engaño ya construida por el propio juego, no una interpretación nuestra: Fakeout crea un **señuelo observable** que un rival puede confundir con el jugador real (candidato directo a *signaling/pooling equilibrium* — el rival no puede distinguir el tipo real del señuelo sin gastar un disparo). "Fingir el teletransporte" en Gatecrash es, explícitamente, una acción diseñada para ser **multívoca** (ver *robust action*, Padgett-Ansell en `mapeo-conceptos-investigaciones.md`): el rival que ve activarse una baliza no puede saber si Yoru realmente se movió o no sin gastar recursos de verificación propios. Esto hace de Yoru el agente con la operacionalización más directa de toda la taxonomía de niven.md — no hace falta forzar la conexión, está en el diseño de la habilidad.

### Omen — Controlador

| Habilidad | Tipo | Costo | Usos/cooldown | Qué hace |
|---|---|---|---|---|
| Shrouded Step | Básica | 100 | 2 por ronda | Canaliza brevemente y teletransporta a un punto marcado. |
| Paranoia | Básica | 250 | 1 por ronda | Proyectil que aplica nearsight (visión corta) y ensordece a todos los jugadores en su trayecto durante 2s. |
| Dark Cover | Firma | 150 | 2 por ronda, cooldown 40s, dura 15s | Entra en "visión de sombra" (ve el mapa sin estar físicamente ahí) y lanza un humo a distancia, ajustable mientras lo coloca. |
| From the Shadows | Ultimate | 7 puntos | 4s de teletransporte | Teletransporte largo a cualquier punto del mapa; durante el trayecto aparece como una sombra destructible en el destino (el rival puede verlo y dispararle antes de que llegue). |

**Nota para NIVEN:** Dark Cover (colocar humo sin exponerse físicamente, viendo el mapa remotamente) es candidato a **information denial** unidireccional — reduce la información del rival sin que Omen arriesgue su propia posición real, asimetría de riesgo que debería pesar distinto en cualquier métrica de "sacrificio" o "exposición". From the Shadows es el caso inverso interesante: es movilidad de alto valor que **sí es observable y contestable** por el rival (la sombra se puede disparar), así que no es un escondite gratuito — hay una ventana de vulnerabilidad real que un modelo de inspección (Tsebelis) podría capturar.

### Sova — Iniciador

| Habilidad | Tipo | Costo | Usos/cooldown | Qué hace |
|---|---|---|---|---|
| Owl Drone | Básica | 400 | 1 por ronda, 5s entre dardos | Dron controlable que dispara un dardo que revela enemigos repetidamente mientras los detecta. |
| Shock Bolt | Básica | 150 | 2 por ronda | Flecha explosiva que daña en área (1-75 según distancia al centro); se le puede dar más velocidad o hasta dos rebotes. |
| Recon Bolt | Firma | Gratis | 1 por ronda, cooldown 50s | Flecha que revela repetidamente enemigos cercanos en rango y línea de visión; también admite velocidad ajustable y hasta dos rebotes. |
| Hunter's Fury | Ultimate | 8 puntos | 3 disparos por activación | Ondas de daño (80 por disparo) que además revelan a cualquier enemigo golpeado. |

**Nota para NIVEN:** Recon Bolt y Owl Drone son prácticamente la definición mecánica de **reducción de incertidumbre sin exponerse** (si no son destruidos) — el caso de libro de "información gratis" que baja el nivel de incertidumbre propio sin necesariamente dar una señal legible al rival sobre la intención futura de Sova (más allá de "esta zona fue escaneada"). Son además **destructibles**, lo que los vuelve un caso medible de *juego de inspección*: el rival puede pagar el costo de destruirlos para negar la información, un dato de "costo de inspección" literal y observable (¿cuántas veces se destruye el dron/dardo antes de revelar nada?).

### Cypher — Centinela

| Habilidad | Tipo | Costo | Usos/cooldown | Qué hace |
|---|---|---|---|---|
| Trapwire | Básica | 200 | 2 | Cable trampa destructible entre dos superficies; si un enemigo lo activa y no lo destruye a tiempo, queda enlentecido y su posición se revela tras una demora. |
| Cyber Cage | Básica | 100 | 2 | Jaula cilíndrica que bloquea visión y emite una señal audible si un enemigo la toca; dura 7.25s. |
| Spycam | Firma | Gratis | 1, cooldown 20s (recuperada) / 45s (destruida) | Cámara destructible e invisible tras colocarse; se puede controlar y disparar un dardo que revela posiciones cada 2s hasta que la cámara se retira. |
| Neural Theft | Ultimate | 7 puntos | — | Se activa sobre un enemigo muerto; tras una demora, "roba" dos revelaciones instantáneas de la posición de los enemigos vivos. |

**Nota para NIVEN:** todo el kit de Cypher es vigilancia pasiva y persistente (contraste directo con el escaneo activo de Sova) — es el caso más claro de **contrainteligencia** del lado "detectar al que viene a investigarte": Trapwire y Spycam generan la misma pregunta que el juego de inspección (¿el rival paga el costo de destruir la trampa/cámara, o avanza a ciegas?). Neural Theft es un caso distinto y más inusual: convierte una baja ya ocurrida en información adicional sobre los vivos — es una recontextualización retroactiva del valor de una muerte pasada, cercano a la idea de "sacrificio estratégico" del brainstorm original, aunque acá no es la víctima la que decide el sacrificio.

---

## Discrepancias e incertidumbres encontradas

- No se confirmó en fuente directa qué pasa con el reloj de detonación del Spike si el equipo atacante completo es eliminado después de plantar (se asumió, por conocimiento general del juego, que el Spike sigue corriendo — pero queda marcado como no verificado en esta pasada, no como hecho).
- El pool exacto de mapas competitivos activos y el detalle de visión/sonido (campo de visión, rango de audio) no aparecieron en las fuentes consultadas; posiblemente estén en documentación más técnica o en la propia documentación de GRID.
- Los términos "eco round" y "force buy" no están en la terminología oficial de las fuentes revisadas — son terminología de comunidad/análisis, consistente con el sistema de créditos pero no confirmada palabra por palabra en fuente oficial.

## Qué falta para la siguiente pasada

- El resto del roster (no se cubrió acá) — en particular, agentes con mecánicas de equipo o revelación colectiva no representadas en estos 5.
- Las capas empírica (partidas profesionales reales), discursiva (debates de coaches/analistas) y estratégica (doctrinas competitivas vigentes) — esta pasada cubrió solo reglamentaria y mecánica.
- La capa epistemológica (qué sabe cada jugador en cada momento) requiere cruzar esto con la granularidad real de los datos de GRID, todavía no inspeccionada.
- Confirmar directamente en una fuente oficial el comportamiento del Spike tras un wipe completo del equipo atacante post-plant.

## Atribución

Datos de reglas y habilidades tomados de `wiki.playvalorant.com` (páginas Agents, Jett, Yoru, Omen, Sova, Cypher, Spike, Credits) y de una búsqueda web puntual para timers de ronda/fase de compra/formato de partida (tech-critter.com, neuralboost.gg, entre otros resultados agregados — ver nota de verificación arriba). Ningún dato de este documento proviene de memoria de entrenamiento del modelo sin verificación contra fuente.
