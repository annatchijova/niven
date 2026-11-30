*Español · [English](mapa-de-fuentes_EN.md)*

# Mapa de fuentes: capas empírica, discursiva y estratégica

**Esto no es un análisis. Es un mapa de fuentes.** Dice qué existe, dónde, cómo se accede y qué tan confiable parece cada cosa, para que Anna decida por dónde empezar su propia lectura. Ninguna de las fuentes listadas acá fue leída a fondo — eso es trabajo deliberadamente manual, no delegado, consistente con cómo se viene llevando el resto de esta investigación.

Corresponde a las tres capas que faltan de las seis que propone niven.md: empírica, discursiva y estratégica. Las dos primeras (reglamentaria, mecánica) ya están en `fundamentos-del-juego.md`. La sexta (epistemológica) no es un problema de fuentes sino de diseño del propio motor de NIVEN — no aplica acá.

---

## 1. Capa empírica — partidas profesionales con datos reconstruibles

| Fuente | Qué expone | Formato | Acceso | Cobertura/vigencia |
|---|---|---|---|---|
| **GRID — File Download API** (`docs.grid.gg`, sección específica del hackathon en `grid.helpjuice.com/cloud9-x-jetbrains-hackathon`) | Series Events (`.jsonl.zip`) y Post-Series State (`.json`) por `series_id` — economía de ronda, uso de habilidades, eventos de plant/defuse del Spike, loadouts, probabilidad de clutch en tiempo real (según la página de producto de GRID) | JSONL + JSON anidado | Requiere `x-api-key`; la página de ayuda específica del hackathon **no confirma si VALORANT está habilitado en ese endpoint ni cómo obtener el `series_id` correcto** — esto hay que probarlo directo con la API, no asumirlo de la documentación | GRID es partner oficial de Riot; cobertura de partidas pro, profundidad exacta sin confirmar |
| **Riot Games Open Access** (`grid.gg/riot-open-access`) | Central Data Feed + Series State API (incluye Loopfeed) para VCT, gratis para estudiantes/investigadores/hobbistas/desarrolladores early-stage. Lanzado oficialmente el **17 de noviembre de 2026** | API (datos en vivo con 5 min de delay) | Gratis, requiere registro | Nuevo — anunciado hace menos de dos semanas de esta investigación; cobertura histórica hacia atrás sin confirmar todavía, ver `grid.helpjuice.com/.../what-historical-data-does-grid-offer` |
| **vlr.gg** | Resultados, estadísticas por partida/mapa (K/D/A, ACS, rating), datos ronda por ronda, kill matrix, desglose de economía, historial head-to-head, veto de mapas | HTML (sitio público); hay APIs no oficiales de terceros que lo scrapean (ver abajo) | Gratis, sin API oficial propia | Cobertura amplia y activa de la escena pro, es la referencia de facto de la comunidad competitiva |
| **APIs no oficiales sobre vlr.gg** (`vlrggapi`, `vlr-gg-api`, scraper de Apify, `VLRdevAPI`, dataset en Kaggle) | Los mismos datos de vlr.gg pero en JSON tipado, sin tener que scrapear HTML a mano | JSON / SDK Python | Gratis, algunas sin API key | Dependen de que el mantenedor siga actualizando el scraper — riesgo real de que alguna esté abandonada; verificar actividad reciente del repo antes de depender de una en particular |

**Riesgo de pago/suscripción:** ninguna de las anteriores parece de pago para el nivel de acceso que necesitaría NIVEN (GRID vía el programa del hackathon + Open Access, vlr.gg es gratis). El riesgo real no es el costo, es la **incertidumbre sobre qué expone exactamente GRID para VALORANT** — la documentación específica del hackathon es genérica y no lo confirma.

**Por dónde empezar:** la página de GRID específica del hackathon (`grid.helpjuice.com/cloud9-x-jetbrains-hackathon/how-do-i-use-la-file-download-api`) y, en paralelo, generar una API key de Riot Games Open Access para comparar qué da cada canal con la misma partida. No hay sustituto para probar la API con una `series_id` real antes de diseñar nada sobre estos datos.

---

## 2. Capa discursiva — comentario de analistas, coaches y jugadores

| Fuente | Qué es | Por qué es relevante | Riesgo |
|---|---|---|---|
| **The VALORANT Coach (Noizeeh)** — YouTube | VOD reviews de jugadores pro, cobertura de VCT, guías de mejora, llevado por un coach con +10 años en esports | Comentario explícito de por qué una decisión táctica fue buena o mala, no solo qué pasó | Es la opinión de una sola persona — útil como entrada, no como consenso |
| **Valorant Ascended** — YouTube | Análisis de nivel alto de jugadas y estrategia pro, por un creador de contenido de Acend Club | Perspectiva desde adentro de una org pro | Mismo riesgo de opinión individual |
| **Plat Chat VALORANT** — podcast (listado en `vlr.gg/18690`) | Panel con un analista/caster de VCT, un ex-dueño de equipo de CS, un caster VCT y un ex-jugador/caster de Overwatch | Formato de discusión con varias voces, no una sola — mejor para ver dónde los analistas **discrepan**, que es justo donde aparecen preguntas de investigación genuinas (señalado como valioso en niven.md) | Formato conversacional, no un documento citable — hay que tomar notas propias, no hay transcript estructurado confirmado |
| **Cuentas de analistas VCT en X**: Fritzz (@fritzzcasts, VCT/Nodwin), Lothar (analista VCT EMEA), Bramz (@bramzFPS, caster/analista VCT francés), Adeux (@adeuxVAL, analista LVP/VCT EMEA), MitchMan (comentarista VCT EMEA) | Hilos y clips de análisis táctico puntual | Acceso rápido a lectura profesional de una jugada concreta, en tiempo cercano al partido | Varias de las menciones encontradas en la búsqueda son de publicaciones viejas (2021-2023) — **hay que verificar actividad reciente de cada cuenta antes de tratarla como fuente vigente**, no asumir por el resultado de búsqueda |
| **Foros/comunidad** (vlr.gg tiene foro propio integrado, además de subreddits) | Discusión de aficionados y, a veces, de gente de la escena pro bajo seudónimo | Volumen alto, puede tener señal real mezclada con ruido | Sin filtro de rigor — tratar como fuente de hipótesis a verificar, nunca como evidencia por sí sola |

**Riesgo de pago/suscripción:** ninguno de estos canales requiere pago para consumir el contenido relevante.

**Por dónde empezar:** Plat Chat VALORANT, específicamente por el formato de panel — es la fuente con más probabilidad de mostrar un desacuerdo real entre analistas sobre una misma jugada, que es lo que niven.md ya identificó como el punto de entrada más productivo a esta capa.

---

## 3. Capa estratégica — doctrina táctica, composiciones, tendencias por parche

**Advertencia importante encontrada en esta pasada:** la mayoría de los "tier list" de agentes que aparecen en una búsqueda genérica (u.gg, lfcarry, valohub, metabot.gg, propelrc, battlepooja) están armados sobre **datos de cola clasificada (ranked)**, no sobre la escena profesional VCT. Son fuentes legítimas para entender el metajuego general del parche, pero **no son equivalentes a la doctrina competitiva profesional** — mezclarlas sin esa distinción sería exactamente el tipo de error metodológico que niven.md quiere evitar (confundir "lo que juega la mayoría en ranked" con "lo que juegan los equipos pro y por qué").

| Fuente | Qué es | Nivel | Riesgo |
|---|---|---|---|
| **vlr.gg** (foros + artículos propios, ej. "VCT Champions 2026 tier list", "Vct comps that were good before") | Análisis de composiciones y metajuego específicamente de la escena **profesional**, escrito por la comunidad competitiva | Pro (VCT) | Calidad variable según el autor del hilo/artículo — no es editorial, es comunidad |
| **Tier lists de ranked** (u.gg, lfcarry, valohub, metabot.gg, redbull, esports.gg) | Win rate y pick rate por agente, agrupados por rango de cola clasificada | Ranked, no pro | Útil solo como contraste — "esto es lo que juega la base de jugadores" vs. "esto es lo que juegan los equipos pro", nunca como sustituto de uno por el otro |
| **Recaps post-torneo de VCT** (cobertura de medios de esports, ej. Inven Global, artículos de Wikipedia sobre cada evento VCT 2026) | Resultados y análisis posterior a eventos grandes (Masters, Champions) | Pro | Buena fuente de contexto de resultados; el análisis táctico profundo suele estar en video (VOD review), no en el texto del recap |

**Riesgo de pago/suscripción:** ninguno de lo anterior requiere pago.

**Por dónde empezar:** vlr.gg directamente — no por una tier list de terceros — buscando específicamente hilos/artículos etiquetados como análisis de comps de VCT (no de ranked), y cruzando composiciones ganadoras de los últimos Masters/Champions 2026 contra lo que digan los analistas de la capa discursiva sobre esas mismas partidas.

---

## Resumen por capa

| Capa | Fuentes concretas encontradas | ¿Pobre en fuentes? |
|---|---|---|
| Empírica | 4 (GRID hackathon, Riot Open Access, vlr.gg, APIs no oficiales sobre vlr.gg) | No — es la capa con más estructura y variedad de acceso programático |
| Discursiva | 3 tipos de fuente + 5 cuentas individuales de X | No, pero es la más dispersa y la que exige más verificación manual de vigencia |
| Estratégica | 3 tipos de fuente, con una distinción importante (ranked vs. pro) que hay que mantener explícita | No, pero el riesgo específico es mezclar fuentes de nivel distinto sin darse cuenta |

Ninguna capa resultó pobre en fuentes — el dominio está mucho más documentado públicamente de lo que uno asumiría antes de buscar. El riesgo no es falta de material: es la mezcla involuntaria de niveles (ranked vs. pro) y la necesidad de verificar vigencia real de cuentas/canales antes de citarlos como fuente activa.

## Lo que queda pendiente

- Probar la File Download API de GRID con un `series_id` real de VALORANT para confirmar qué campos trae de verdad.
- Verificar actividad reciente (últimos meses, no resultados viejos de búsqueda) de las cuentas de X listadas antes de seguirlas como fuente de trabajo.
- Una vez que Anna haga su propia lectura manual de estas fuentes, este documento debería actualizarse con lo que efectivamente resultó útil y lo que no — es un punto de partida, no un catálogo cerrado.
