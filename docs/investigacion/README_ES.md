*Español · [English](README.md)*

# Investigación — índice

Documentos de investigación de dominio para NIVEN, en orden de producción. Cada uno existe en español e inglés (link cruzado arriba de cada archivo), salvo donde se indica lo contrario; español es el idioma de trabajo, inglés es el canónico del repo.

- [`mapeo-conceptos-investigaciones.md`](mapeo-conceptos-investigaciones.md) — qué formalismos de `annatchijova/investigaciones` (teoría de juegos, teoría de grafos, abducción peirceana, diseño experimental de reputación) son candidatos a operacionalizarse en VALORANT, y qué falta verificar en cada caso.
- [`arquitectura-transferible-corvus-gambit-argos.md`](arquitectura-transferible-corvus-gambit-argos.md) — qué patrones arquitectónicos de proyectos previos (CORVUS, CRONOS, GAMBIT, ARGOS, vigia-repo) se trasladan a NIVEN: corroboration gate, veredicto sellado antes del LLM, esquema de traza de hipótesis, baseline conductual adaptativo. Incluye el caso confirmado del módulo Carnegie descartado por falsos positivos, como precedente de qué no hacer.
- [`fundamentos-del-juego.md`](fundamentos-del-juego.md) — capas reglamentaria y mecánica: dinámica y objetivos del juego (rondas, Spike, economía, información), los 4 roles funcionales y el roster completo de 30 agentes, cada uno con nota de conexión (o no) a la taxonomía de inteligencia/contrainteligencia del proyecto.
- [`mapa-de-fuentes.md`](mapa-de-fuentes.md) — dónde están las fuentes para las capas empírica, discursiva y estratégica (partidas pro documentadas, comentario de analistas/coaches, doctrina táctica competitiva) y por dónde empezar a leer. Mapa de fuentes, no análisis.
- [`teoria-de-la-mente.md`](teoria-de-la-mente.md) — aplicación de teoría de la mente (ToM bayesiana, IRL, nivel-k, I-POMDP, explotación segura, engaño en planificación de rutas, control reflexivo, ToM en LLMs) a inteligencia y contrainteligencia competitiva; incluye un inventario de 15 componentes derivados y 5 hipótesis falsables contra datos GRID.
- [`dominio-hackathon-y-perfilamiento.md`](dominio-hackathon-y-perfilamiento.md) — framing del hackathon (categoría, criterios, jurado, reglas de uso de datos), contexto competitivo de Cloud9 (temporada 2027, Game Changers), estructura completa del juego, qué expone y qué no expone GRID, lectura de la política de Riot sobre *scouting*, y un inventario de 14 ofertas concretas de producto mapeadas a criterios del jurado.
- [`agentes-roles-y-percepcion.md`](agentes-roles-y-percepcion.md) — por qué 5 jugadores y 4 roles, cómo se complementan en el diseño y en la práctica profesional (clustering de composiciones, doble controlador), la brecha entre lo que la gente cree y lo que muestran los datos de Riot, y qué opina la comunidad de cada agente — con 7 consecuencias de diseño para NIVEN, incluida una hipótesis nueva (H6) sobre exposición de duelistas de alta movilidad.
- [`fuentes-discursivas/`](fuentes-discursivas/README_ES.md) — los dos volúmenes "Valorant por dentro" (investigación social/etnográfica sobre la comunidad de jugadores, testimonios en 6 idiomas, 2020–2026). **Autoría de ChatGPT, no de Claude** — ver sección de Autoría abajo.
- [`abduccion-aliseda-curaduria.md`](abduccion-aliseda-curaduria.md) — curaduría de *Abductive Reasoning* de Atocha Aliseda (Springer, 2006): el puente formal entre Peirce y un sistema de hipótesis rivales con procedencia (teoría de fondo `Θ`, explanandum `φ`, explicación candidata `α`, consistencia, minimalidad, tableaux semánticos, novedad vs. anomalía, revisión local/global), con conexiones a `dynamic-incident-response-es` e `investigaciones` y una ficha de hipótesis reutilizable.
- [`f1-valorant-inteligencia-competitiva.md`](f1-valorant-inteligencia-competitiva.md) — comparación conceptual entre la Fórmula 1 y VALORANT como problemas de inteligencia competitiva: dónde la analogía rinde (señalización costosa de Spence, undercut/overcut como inferencia bajo estado oculto, planificación inversa de Baker-Saxe-Tenenbaum) y dónde se rompe (sandbagging con el efecto de combustible invertido, atribuciones sin prueba), con una matriz de hipótesis rivales y una auditoría punto por punto de una analogía propuesta por Claude.

## Autoría

Los documentos de investigación de NIVEN están redactados por modelos de IA bajo pregunta, alcance y dirección editorial de Anna Tchijova — mismo criterio que usa el repositorio `investigaciones`. La mayoría de los documentos de esta carpeta son de **Claude (Anthropic)**. La excepción es `fuentes-discursivas/` (los dos volúmenes "Valorant por dentro"), redactados por **ChatGPT (OpenAI)**.

## Qué falta

Las capas empírica y estratégica completas (la discursiva ya tiene lectura hecha en `fuentes-discursivas/`). Lectura manual en curso.
