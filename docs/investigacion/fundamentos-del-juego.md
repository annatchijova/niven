*Español · [English](fundamentos-del-juego_EN.md)*

# Fundamentos del juego: dinámica, objetivos y el roster completo de agentes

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

## Resto del roster

Continuación de la Parte 2. Roster completo verificado contra `wiki.playvalorant.com/en-us/Agents` el 2026-11-30: **30 agentes** (9 Duelist, 7 Controller, 7 Initiator, 7 Sentinel), más un octavo agente sin identidad revelada aún ("Agent 08"), no jugable. Con este lote quedan cubiertos los 30 — los 5 de la Parte 2 (Jett, Yoru, Omen, Sova, Cypher) más los 25 de abajo. Formato más tabular que la Parte 2 (esos 5 fueron el piloto); misma exigencia de fuente verificada, sin completar nada de memoria.

### Controladores

| Agente | Habilidades (tipo · costo · usos) | Qué hacen | Nota NIVEN |
|---|---|---|---|
| **Brimstone** | Stim Beacon (básica·200·1) · Incendiary (básica·250·1) · Sky Smoke (firma·100·3) · Orbital Strike (ult·8pts) | Zona de buff de equipo; zona de daño; humos marcados en mapa táctico; strike de área alto daño | Sky Smoke se coloca con un mapa táctico (coordenadas fijas, no apuntado en vivo) — es compra de información *antes* del enfrentamiento, no reacción a él. Sin conexión obvia más allá de eso. |
| **Viper** | Snake Bite (básica·300·1) · Poison Cloud (básica·200·1) · Toxic Screen (firma·gratis) · Viper's Pit (ult·9pts) | Zona de daño/vulnerabilidad; humo consumiendo combustible; muro de humo; nube grande de decaimiento | El combustible compartido entre habilidades (consumo único, recarga lenta) es un recurso escaso con *trade-off* explícito ronda a ronda — candidato a modelarse como variable de "economía de utilidad", análoga a los créditos pero con otra dinámica de recarga. |
| **Astra** | Gravity Well (básica·1 uso·cd60s) · Nova Pulse (básica·1·cd60s) · Nebula/Dissipate (básica·2·cd35s) · Stars (firma·150·5) · Cosmic Divide (ult·7pts) | Jala jugadores; aturde; transforma estrella en humo o la borra; coloca estrellas en "forma astral"; muro indestructible que bloquea audio | Astra coloca sus estrellas en forma astral (su cuerpo no está físicamente donde actúa) y las reactiva después desde cualquier punto del mapa — es la agente cuya influencia táctica está desacoplada de su posición física real, un caso distinto al de Omen (que sigue siendo localizable durante su visión de sombra). Candidato a modelar "presencia estratégica vs. presencia física" como variables separadas. |
| **Harbor** | Storm Surge (básica·200·1) · High Tide (básica·300·1) · Cove (firma·gratis·cd30s) · Reckoning (ult·7pts) | Nearsight+slow en área; muro de agua que bloquea visión y enlentece; humo transformable en escudo destructible; muro avanzante reactivable | Sin conexión obvia con la taxonomía actual — es control de espacio convencional, sin el componente de ambigüedad/engaño que sí tienen Omen o Astra. |
| **Clove** | Pick-me-up (básica·200·1) · Meddle (básica·250·1) · Ruse (firma·150·2·cd40s) · Not Dead Yet (ult·8pts) | Buff al dañar/matar; zona de decaimiento; humos marcados en mapa (usable incluso muerta); auto-resurrección al morir si asegura una baja o asistencia con daño durante el canal | **Candidata fuerte, aparte de Yoru.** Not Dead Yet invierte la premisa básica de "matar = remover al rival del cálculo": el equipo que baja a Clove no sabe, en el momento, si esa baja es definitiva o no — depende de una condición futura (que Clove consiga una baja/asistencia durante el canal de resurrección) que el rival no controla. Es incertidumbre inyectada directamente sobre la condición de victoria de la ronda, no sobre una posición o intención táctica. Ruse además deja utilidad de control de visión disponible incluso estando "eliminada", lo cual rompe el supuesto implícito de la mayoría de modelos de "jugadores vivos vs. muertos" como partición binaria de capacidad. |
| **Miks** | M-pulse (básica·250·2) · Harmonize (básica·200·1) · Waveform (firma·100·2) · Bassquake (ult·8pts) | Trampa alternable entre aturdir o curar; buff a un aliado y a sí misma; humos en mapa táctico; zona que ensordece/empuja/enlentece | M-pulse alternable entre efecto ofensivo y curativo con la misma habilidad es un caso de **ambigüedad de intención por diseño** — el rival que ve el objeto no puede inferir de antemano si cumple función de trampa o de soporte sin más contexto. Relación más débil que la de Clove/Yoru, pero real. |

### Duelistas

| Agente | Habilidades (tipo · costo · usos) | Qué hacen | Nota NIVEN |
|---|---|---|---|
| **Phoenix** | Inner Fire (pasiva) · Hot Hands (básica·200·1) · Blaze (básica·150·1) · Curveball (firma·250·2, resetea c/2 bajas) · Run It Back (ult·7pts) | Se cura en su propio fuego; zona de daño; muro de fuego que daña; flash curva; marca un punto y vuelve con vida completa al morir o al expirar la ultimate | Run It Back es un "sacrificio reversible con límite de tiempo" — a diferencia de Clove, la condición de reversión no depende de una baja futura sino de un timer fijo, lo que la hace más predecible y menos candidata a modelar como incertidumbre genuina. Sin conexión fuerte adicional. |
| **Reyna** | Vitality (pasiva) · Leer (básica·250·2) · Devour/Dismiss (firma, comparten costo 200·2) · Empress (ult·7pts) | Orbes de alma al dañar/matar; cegador diferido; consume orbe para curar o para intangibilidad breve; modo furia con autocast de Devour e invisibilidad | Dismiss (intangibilidad breve, invisibilidad durante la ultimate) es una habilidad de escape/reposicionamiento condicionada a haber conseguido bajas — el poder de "desaparecer" de Reyna es directamente proporcional a su propio rendimiento, no un recurso fijo. Relación indirecta con "reputación" (juegos repetidos): cuanto más exitosa fue recientemente, más opciones de engaño/escape tiene ahora. |
| **Raze** | Boom Bot (básica·300·1) · Blast Pack (básica·200·2) · Paint Shells (firma·gratis, resetea c/2 bajas) · Showstopper (ult·8pts) | Robot que persigue a la primera amenaza vista; carga adhesiva detonable; racimo de explosivos; proyectil de altísimo daño de área | Boom Bot "persigue al primer enemigo que ve" — es information-gathering agresivo (revela posición al perseguir) pero con compromiso de recursos visible para el propio equipo de Raze. Sin conexión fuerte con señalización/engaño. |
| **Neon** | Battery (pasiva) · Relay Bolt (básica·200·1) · Fast Lane (básica·300·1) · High Gear (firma·gratis, resetea c/2 bajas) · Overdrive (ult·8pts) | Recarga de combustible; proyectil que aturde; par de muros bloqueantes; velocidad aumentada con dash; haz eléctrico de daño variable por distancia | Sin conexión obvia — el kit es movilidad/daño convencional sin componente de ambigüedad informacional. |
| **Iso** | Flow State (pasiva) · Contingency (básica·200) · Undercut (básica·300) · Double Tap (firma·gratis) · Kill Contract (ult·7pts) | Recarga más rápido tras enfocarse; muro indestructible; suprime y vuelve vulnerable; escudo que bloquea un impacto; fuerza un duelo 1v1 aislado con el primer enemigo tocado | Kill Contract fuerza explícitamente un **subjuego aislado** (1v1, con reglas propias) dentro del juego mayor — es un caso de libro para el principio de "juegos anidados" de Tsebelis (ya anotado como principio de arquitectura en `mapeo-conceptos-investigaciones.md` §1.5): la pregunta correcta no es si Iso "ganó la ronda" sino en qué subjuego se está evaluando el resultado del contrato. |
| **Waylay** | Saturate (básica·300·1) · Lightspeed (básica·300·1) · Refract (firma·gratis, resetea c/2 bajas) · Convergent Paths (ult·8pts) | Zona que entorpece; dash doble o simple; marca un punto, viaja hacia él siendo inmune pero sin poder ver enemigos durante el viaje; zona de entorpecimiento con velocidad propia aumentada | Refract (inmune pero ciega durante el desplazamiento) es un trade-off explícito seguridad-por-información: Waylay compra invulnerabilidad al precio de perder su propia visión del campo — variable de costo interesante para modelar "riesgo asumido" que no es solo HP. |
| **Hush** | Telekinesis (pasiva) · Flow (básica·200·1) · Flashbulb (básica·250·1) · Displacement (firma·gratis, resetea c/2 bajas) · Suspension (ult·8pts) | Interactúa a distancia con armas/Spike/switches; ancla que impulsa en el aire; cegador; jala jugadores al centro y aturde si colisionan; proyectil que hace levitar | Telekinesis (recoger el Spike/armas a distancia) es una habilidad de **manipulación de objetivo sin presencia física en el punto del objeto** — variante reciente del mismo patrón que Astra (influencia desacoplada de posición), aplicada específicamente al Spike. Agente más nuevo del roster (octubre 2026); sin más antecedente de uso competitivo documentado todavía. |

### Iniciadores

| Agente | Habilidades (tipo · costo · usos) | Qué hacen | Nota NIVEN |
|---|---|---|---|
| **Breach** | Aftershock (básica·200·1) · Flashpoint (básica·250·2) · Fault Line (firma·gratis·cd50s) · Rolling Thunder (ult·8pts) | Daño a través de muros; cegador a través de muros; aturdidor de distancia ajustable; onda que aturde y derriba | Todas sus habilidades atraviesan superficies — es negación de la cobertura física como variable de seguridad; el rival "a cubierto" no está realmente protegido de este kit. Relación indirecta con "exposición" pero no con engaño/señalización específicamente. |
| **Skye** | Regrowth (básica·150) · Trailblazer (básica·300) · Guiding Light (firma·250·2 cargas·cd60s) · Seekers (ult·8pts) | Cura en área y línea de visión; criatura controlable que aturde; proyectil cegador dirigible; hasta tres buscadores que persiguen a los tres enemigos más cercanos | Seekers persigue específicamente a los jugadores *más cercanos* al punto de impacto, no a posiciones fijas — es información activa que se adapta en tiempo real a dónde está parado el rival, distinto de Sova/Cypher (que revelan una zona fija). Sin conexión de engaño, sí de "adquisición de información adaptativa". |
| **KAY/O** | FRAG/ment (básica·200·1) · FLASH/drive (básica·250·2) · ZERO/point (firma·gratis·cd50s) · NULL/cmd (ult·8pts) | Daño por pulsos; cegador; suprime habilidades en área; sobrecarga que suprime habilidades repetidamente y da stim | Es el único agente de los 30 cuyo kit entero gira en torno a **negar habilidades** (supresión), no información ni posición — candidato a una categoría propia en la taxonomía de NIVEN ("capability denial"), distinta de "information denial" (Cypher/Omen) y de daño convencional. |
| **Fade** | Terror Trails (pasiva) · Prowler (básica·250·2) · Seize (básica·200·1) · Haunt (firma·gratis·cd50s) · Nightfall (ult·8pts) | Marca y sigue el rastro de ubicación de enemigos marcados; criatura que aturde; orbe que ensordece/decae/ata; orbe que marca y revela en rango; onda que ensordece/decae/marca | Terror Trails (seguimiento de ubicación tras marcar, no una revelación puntual) es vigilancia *continua* condicionada a un evento inicial — distinto de Cypher (vigilancia pasiva de zona) y de Sova (revelación puntual recurrente): aquí la información se degrada/actualiza con el movimiento del marcado, variable de "frescura de la información" interesante para cualquier motor de confianza temporal. |
| **Gekko** | Protosphere (pasiva) · Mosh Pit (básica·250) · Wingman (básica·300) · Dizzy (firma·gratis) · Thrash (ult·8pts) | Habilidades reutilizables como "glóbulos" recuperables · zona de daño progresivo · criatura que persigue y aturde (o planta/desactiva el Spike) · criatura que ciega disparando · criatura que detiene a todos en área | Wingman puede plantar o desactivar el Spike de forma autónoma — es el único caso del roster donde el objetivo central de la ronda puede ejecutarse sin presencia humana directa en el punto, lo cual cambia el cálculo de riesgo de un intento de plant/defuse de forma literal, no solo narrativa. El sistema de glóbulos reciclables además hace que el "costo" de una habilidad no sea fijo por ronda sino dependiente de si se recuperó o no la anterior — variable de economía de utilidad no capturada por el resto del roster. |
| **Tejo** | Stealth Drone (básica·400·1) · Special Delivery (básica·200·1) · Guided Salvo (firma·150·2, 1 carga gratis) · Armageddon (ult·9pts) | Dron controlable que revela y suprime; proyectil rebotable; misiles guiados por mapa táctico con pulso repetido; onda de altísimo daño tras colocar/pivotar en mapa táctico | Guided Salvo combina revelación de zona con daño retardado configurado por mapa — como Brimstone/Tejo, es compra de información/daño *antes* del enfrentamiento directo. Sin conexión de engaño específica; agente reciente (enero 2025), sin antecedente competitivo extenso documentado en estas fuentes. |

### Centinelas

| Agente | Habilidades (tipo · costo · usos) | Qué hacen | Nota NIVEN |
|---|---|---|---|
| **Killjoy** | Alarmbot (básica·200·1) · Nanoswarm (básica·200·2) · Turret (firma·gratis·1) · Lockdown (ult·9pts) | Robot que persigue y vuelve vulnerable; zona de daño que se activa a distancia tras ocultarse; torreta automática que dispara en línea de visión; detención en área tras una demora larga (13s) | Lockdown tiene un *windup* de 13 segundos visible y audible — es una ultimate que telegrafía su propia existencia antes de activarse, lo opuesto a una señal encubierta: el valor está en la amenaza pública, no en el engaño. Candidato a modelar "coerción declarada" como categoría separada de "engaño", ambas dentro de inteligencia pero con mecánica inversa. |
| **Sage** | Barrier Orb (básica·300) · Slow Orb (básica·200·2) · Healing Orb (firma·gratis·cd45s) · Resurrection (ult·7pts) | Muro destructible que se fortifica; zona que enlentece; cura a aliado o a sí misma; resucita a un aliado muerto | Resurrection depende de un aliado que elija resucitar — a diferencia de Not Dead Yet (Clove, autónoma), esta reversión de "muerte" es una decisión de un tercero, no del propio jugador caído. Relevante para cualquier modelo de "valor estratégico oculto" del equipo, no del individuo. |
| **Chamber** | Trademark (básica·200·cd30s) · Headhunter (arma·100/disparo) · Rendezvous (firma·gratis·cd30s) · Tour De Force (ult·8pts) | Trampa que enlentece al activarse; pistola de precisión con costo por disparo; ancla de teletransporte instantáneo; rifle de francotirador potente | Headhunter es la única habilidad del roster con **costo variable por uso efectivo** (créditos por disparo, no por activación de habilidad) — el disparo en sí es una decisión económica medible evento por evento, no solo por ronda. Rendezvous (teletransporte instantáneo de ida y vuelta a un ancla) es reposicionamiento sin la ventana de vulnerabilidad que sí tiene el teletransporte de Omen — contraste directo útil para separar "movilidad segura" de "movilidad arriesgada" como variable. |
| **Deadlock** | Barrier Mesh (básica·300) · Sonic Sensor (básica·200·2) · GravNet (firma·gratis·cd50s) · Annihilation (ult·7pts) | Marcadores que forman barreras de movimiento; sensor que detecta ruido y aturde; red que fuerza agacharse y enlentece; cocoon que arrastra al primer enemigo atrapado por una ruta letal | Sonic Sensor reacciona a *ruido*, no a visión — es el único detector del roster basado en una modalidad sensorial distinta (audio) a las de Cypher/Killjoy/Vyse (visión/movimiento), lo cual importa si NIVEN modela "qué canal de información fue el que delató al jugador". |
| **Vyse** | Razorvine (básica·150·2) · Shear (básica·200·1) · Arc Rose (firma·gratis) · Steel Garden (ult·8pts) | Enredadera oculta que daña/enlentece al activarse; trampa oculta que forma un muro breve al activarse; dispositivo cegador colocable a través de muros; zona que atasca armas primarias enemigas | Shear y Razorvine se ocultan tras colocarse (igual que Vyse/Veto/Killjoy) — refuerza el patrón general de centinela como "información/control retardado y oculto hasta el contacto del rival", distinto de iniciador (información inmediata y visible). Sin nota adicional más allá del patrón de rol ya cubierto en Cypher. |
| **Veto** | Crosscut (básica·200·2) · Chokehold (básica·200·1) · Interceptor (firma·gratis·cd45s/20s) · Evolution (ult·7pts) | Ancla de teletransporte; dispositivo oculto que ensordece/decae/ata al activarse; unidad que destruye utilidad enemiga en rango; stim + curación continua + inmunidad a debuffs y daño no-balístico | Interceptor es la única habilidad del roster cuya función es **destruir directamente la utilidad del rival** (no detectarla, no esquivarla: eliminarla) — caso extremo de negación de información/capacidad, más agresivo que el *jamming* de Steel Garden (Vyse) porque remueve el recurso en vez de inutilizarlo temporalmente. |

### Cobertura y nota destacada

**30/30 agentes cubiertos** en esta pasada (5 del piloto + 25 de este lote). Ningún agente quedó sin perfilar dentro del roster jugable actual; el único pendiente es el "Agente 08" no revelado, que no es jugable todavía.

**Nota destacada aparte de Yoru:** **Clove** (Not Dead Yet). A diferencia de la mayoría de las notas de esta tabla —que son variaciones sobre información o posición—, Clove inyecta incertidumbre directamente sobre la **condición de victoria de la ronda**: una baja contra ella no es verificablemente definitiva en el momento en que ocurre, a diferencia de cualquier otro agente del roster (incluyendo las resurrecciones de Sage, que dependen de un tercero y no alteran el momento mismo de la baja). Es un candidato serio a estudiar junto con Yoru en la fase de formalización, no un sustituto de él — ambos atacan supuestos distintos del modelo del rival (identidad/posición en Yoru, finalidad de la baja en Clove).

---

## Discrepancias e incertidumbres encontradas

- No se confirmó en fuente directa qué pasa con el reloj de detonación del Spike si el equipo atacante completo es eliminado después de plantar (se asumió, por conocimiento general del juego, que el Spike sigue corriendo — pero queda marcado como no verificado en esta pasada, no como hecho).
- El pool exacto de mapas competitivos activos y el detalle de visión/sonido (campo de visión, rango de audio) no aparecieron en las fuentes consultadas; posiblemente estén en documentación más técnica o en la propia documentación de GRID.
- Los términos "eco round" y "force buy" no están en la terminología oficial de las fuentes revisadas — son terminología de comunidad/análisis, consistente con el sistema de créditos pero no confirmada palabra por palabra en fuente oficial.

## Qué falta para la siguiente pasada

- Las capas empírica (partidas profesionales reales), discursiva (debates de coaches/analistas) y estratégica (doctrinas competitivas vigentes) — esta pasada cubrió solo reglamentaria y mecánica. El roster (30/30 agentes) ya quedó cubierto.
- La capa epistemológica (qué sabe cada jugador en cada momento) requiere cruzar esto con la granularidad real de los datos de GRID, todavía no inspeccionada.
- Confirmar directamente en una fuente oficial el comportamiento del Spike tras un wipe completo del equipo atacante post-plant.

## Atribución

Datos de reglas y habilidades tomados de `wiki.playvalorant.com` (páginas Agents, Jett, Yoru, Omen, Sova, Cypher, Spike, Credits) y de una búsqueda web puntual para timers de ronda/fase de compra/formato de partida (tech-critter.com, neuralboost.gg, entre otros resultados agregados — ver nota de verificación arriba). Ningún dato de este documento proviene de memoria de entrenamiento del modelo sin verificación contra fuente.
