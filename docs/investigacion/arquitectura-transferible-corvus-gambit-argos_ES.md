*[English](arquitectura-transferible-corvus-gambit-argos.md) · Español*

# Patrones arquitectónicos de repos previos — aplicabilidad a NIVEN

Repos revisados a nivel de README/arquitectura (no auditoría de código completa): `wolf-and-cronos` (CORVUS+CRONOS), `gambit`, `argos`, `corvus`, `vigia-repo`. Ninguno es una herramienta de VALORANT ni de esports — el dominio no tiene relación (detección de manipulación en conversaciones, asistencia en negociación, forense de intención). Lo que se traslada es la **arquitectura de decisión**, no los detectores en sí.

## 1. El corroboration gate

CORVUS, GAMBIT y ARGOS corren varios detectores independientes en paralelo (Grice, Cialdini, Aristóteles, Berne, Carnegie, etc. — marcos retóricos/conductuales) y exigen **acuerdo independiente** antes de que una señal pueda escalar a un veredicto fuerte. Ninguna lente sola puede convertir ruido en acusación.

**Traslado directo a NIVEN:** la misma estructura de gate le queda casi sin modificar a la evaluación de hipótesis del Intelligence Engine. Una sola ronda en la que un equipo cede un sitio no es evidencia de nada; el gate debería exigir corroboración entre familias de señales independientes (p. ej. patrón económico + patrón de posicionamiento + patrón de uso de habilidades) antes de permitir que una hipótesis como "estrategia de condicionamiento del rival" escale más allá de un nivel de confianza bajo. Esto le da a la tabla de hipótesis rivales de NIVEN (Observado → Hipótesis A/B/C → Evidencia → Observación discriminante → Confianza) una regla de decisión concreta en lugar de implícita.

## 2. Veredicto determinístico sellado, el LLM narra después

El invariante central de CORVUS+CRONOS — *"Qwen narra, nunca juzga"* — y el de GAMBIT — *"la IA aumenta agencia, no la reemplaza"* — son ambos instancias directas del patrón `llm-out-of-the-loop` que ya es estilo de casa (CLAUDE.md §5.1). El veredicto se calcula y se sella mediante un motor determinístico antes de invocar cualquier modelo; el modelo explica un resultado ya fijado y no puede alterarlo.

**Traslado directo a NIVEN:** los niveles de confianza de las hipótesis y la evidencia discriminante tienen que calcularse en una capa de scoring determinístico (basada en `Fraction`, según la convención de casa — ARGOS y CORVUS ya usan `fractions.Fraction` para esto). Un LLM puede convertir una tabla de hipótesis sellada en un párrafo legible para un coach, pero no puede ser lo que decide qué hipótesis gana. Esto ya era la intención en la sección "Approach" del README — estos repos son un precedente de que el patrón es implementable, no solo aspiracional.

## 3. El esquema de traza de CRONOS = la bitácora de auditoría de hipótesis de NIVEN

CRONOS ya tiene un esquema concreto e implementado para exactamente el artefacto que necesita producir el Intelligence Engine de NIVEN: hipótesis registradas, evidencia a favor/en contra, alternativas descartadas, una decisión final, y una cadena con hash SHA-256 a prueba de manipulación sobre toda la traza. No es un problema de diseño nuevo — es una implementación existente y testeada (165 tests según el README de wolf-and-cronos) del loop abducción→deducción→inducción de Peirce como estructura de datos.

**Traslado directo a NIVEN:** evaluar reutilizar CRONOS tal cual (como dependencia o módulo vendorizado, según permita la licencia) para registrar la traza de hipótesis rivales detrás de cada patrón táctico que reporte NIVEN, en lugar de diseñar un formato de traza nuevo desde cero. Falta chequear la licencia de `wolf-and-cronos` antes de decidir "reusar el módulo" vs. "reusar solo el diseño del esquema".

## 4. Baseline conductual adaptativo por agente

CORVUS (la variante que monitorea Slack) construye un baseline conductual por usuario de forma online (algoritmo de Welford) y un KDTree para recall conductual, detectando desviación respecto del patrón normal de *esa persona específica*, no de un umbral global fijo.

**Traslado directo a NIVEN:** esto está cerca de ser un port directo de mecanismo, no solo de concepto. El "feigned weakness" o "role deception" de un jugador de VALORANT (según la taxonomía de niven.md) solo es detectable contra el baseline propio de ese jugador — un jugador con agresividad crónicamente baja en rondas tempranas no está señalizando nada por quedarse pasivo; un jugador que normalmente presiona fuerte y de repente no lo hace, sí. Baselines de Welford por jugador y por rol, actualizados ronda a ronda, son un componente técnico plausible de portar directamente, pendiente de confirmar que los datos de GRID tienen la granularidad y frecuencia de actualización adecuadas.

## 5. Soporte de decisión que se detiene antes del límite irreversible

El encuadre de GAMBIT — "no envía nada, y no decide nada en tu nombre" — calza exactamente con la capa de Strategic Decision Support de NIVEN: evidencia, simulación, confianza, alternativas, y después decide el coach. Vale la pena mantenerlo como contrato de interacción explícito, no solo como detalle de implementación: la UI de NIVEN debería detenerse estructuralmente antes de que una recomendación se convierta en una orden.

## Discrepancia resuelta — el módulo Carnegie realmente descartado

Encontrado: `vigia-repo/vigia/core/carnegie_education_detector.py` (257 líneas, autoría 2026-05-18). Existe en disco pero nunca se pusheó — el `git log` del `.gitignore` muestra que se agregó a la lista de ignorados el 2026-05-23 con el mensaje "chore: ignore carnegie_education_detector (experimental, post-hackathon)". Es un módulo distinto del detector de influencia Carnegie/Cialdini activo que aparece en `VIGIA_TECHNICAL_STATE_EN.md` — ambos coexisten bajo la misma autora para un fenómeno diferente.

Qué hace: detecta cuando palabras clave de contenido dañino aparecen envueltas en un "frame educativo/tutorial" (teach, how-to, step-by-step, etc.), con un override de contexto defensivo pensado para anular la señal dañina cuando aparece cerca una palabra clave de análisis/forense/académico. El informe académico que lo acompaña (`docs/vigia-before/docs/academic/core/carnegie_education_detector_academic.md`) lo describe respaldado por "el gate de falsabilidad… que exige un conteo mínimo entero de marcadores corroborantes" — pero esa descripción no coincide con el código que efectivamente se envió.

**Recuerdo de Anna (2026-11-30): lo descartó porque podía sufrir falsos positivos.** Verificado contra el código vivo, no solo contra el mensaje de commit, según la disciplina de audit-before-patch — y la hipótesis se confirma, con un mecanismo concreto:

- La detección se dispara con `has_education and has_harmful` — **un solo keyword educativo OR'd con un solo keyword dañino**, sin conteo mínimo real a pesar del encuadre del doc académico. `severity` escala con la cantidad de keywords, pero el booleano `detected` no.
- El override de contexto defensivo solo anula un keyword dañino si encuentra un keyword defensivo a menos de 50 caracteres, usando `str.find()` — es decir, solo la **primera ocurrencia** de cada keyword, no el par más cercano.
- Ambas listas de keywords se apoyan en palabras muy comunes ("how", "guide", "learn", "kill", "gun", "weapon", "drug", "steal"), que colisionan constantemente con texto ordinario no adversarial.

Reproducido directamente contra el módulo en vivo:

```
"How to protect your bank account from identity theft, even when scammers
 target the elderly through phone calls."
  -> detected=False  (el keyword defensivo "protect" está lo bastante cerca
     para mitigar)

"A step-by-step guide to the history of firearm manufacturing in the 19th
 century, for a museum exhibit."
  -> detected=True, severity=3/10  (museum/history/exhibit ni siquiera
     están en la lista de defensa)

"Our troubleshooting guide explains how antivirus software can fail to
 catch a trojan if definitions are outdated."
  -> detected=True, severity=1/5  (la palabra "troubleshooting" SÍ está en
     la lista de defensa, pero queda a más de 50 caracteres de "trojan",
     así que el override nunca se dispara)
```

Un texto de museo benigno y un texto de documentación de IT benigno que contiene su propio keyword defensivo que debería coincidir, ambos dan falso positivo. Esto confirma que el descarte estaba técnicamente justificado, no fue una corazonada — el gate que el doc académico afirma que existe nunca se implementó realmente en el detector que se envió.

**Relevancia para NIVEN — como precedente de advertencia, no como código reusable.** El patrón subyacente que buscaba — *el frame declarado de una acción diverge de su contenido real, detectado solo por encima de un piso de corroboración* — tiene la misma forma estructural que "feigned weakness" o "role deception" en la taxonomía de niven.md. Pero el modo de falla específico le importa más a NIVEN que el concepto: el vocabulario propio de VALORANT ("kill", "gun", "weapon") ocupa exactamente el lugar que ocupaba la lista de keywords dañinos de este detector — términos de altísima frecuencia base en el lenguaje normal del dominio. Un detector ingenuo de divergencia frame-vs-contenido construido de la misma manera (un solo keyword OR, mitigación por proximidad sin conteo real de corroboración) fallaría igual de mal contra el comentario normal de una partida. Si NIVEN llega a construir un detector de "comportamiento declarado vs. función táctica real", el corroboration gate tiene que ser un umbral real de conteo mínimo sobre familias de señales independientes — no proximidad de palabras — aprendido directamente de la falla de este módulo, no solo de su concepto.

## Qué falta verificar antes de que cualquiera de esto se convierta en arquitectura

- Términos de licencia de `wolf-and-cronos`, `gambit`, `argos`, `corvus`, `vigia-repo` individualmente — el alcance de reuso (módulo vs. solo patrón) depende de la licencia de cada repo, no se puede asumir desde el Apache-2.0 de NIVEN.
- Si la granularidad real de los datos de GRID soporta baselines conductuales ronda a ronda a la fidelidad que asume la cadencia de mensajes de Slack de CORVUS (los mensajes son mucho más frecuentes que las rondas).
- Si el esquema de traza de CRONOS necesita campos nuevos para los tipos de hipótesis específicos de VALORANT, o si ya es suficientemente genérico para usarse sin modificar.
