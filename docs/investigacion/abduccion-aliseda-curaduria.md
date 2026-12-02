*Español · [English](abduccion-aliseda-curaduria_EN.md)*

# Atocha Aliseda — *Abductive Reasoning*
## Ideas de alto rendimiento, lectura guiada y conexiones para investigación

**Fuente trabajada:** Atocha Aliseda, *Abductive Reasoning: Logical Investigations into Discovery and Explanation*, Springer, 2006, 245 páginas. PDF local: `Downloads/Abductive_reasoning.pdf`.

**Huella SHA-256 de la fuente leída:** `d6b13a9594b2920636afd068fd73a3b93d6b4182bc4e32e8f78d49159e38fe70`

**Naturaleza de este documento:** curaduría de ideas. No es un resumen capítulo por capítulo ni una traducción completa. Selecciona tesis, distinciones y mecanismos que vale la pena leer directamente en el libro, los vuelve navegables en español y los conecta —cuando corresponde— con `dynamic-incident-response-es` y `investigaciones`.

**Convenciones de procedencia**

- **[FUENTE]**: paráfrasis fiel de una tesis o construcción del libro. Las páginas son las impresas en el volumen.
- **[LECTURA]**: interpretación que emerge al conectar partes distintas del libro.
- **[APLICACIÓN]**: propuesta de uso en investigación, análisis forense o ingeniería de agentes; no se atribuye a Aliseda.
- **[LÍMITE]**: condición, omisión o punto que el libro deja abierto.

---

## 1. La tesis que organiza todo el libro

### La pregunta correcta no es “¿existe una lógica del descubrimiento?”

**[FUENTE]** “Descubrimiento” mezcla varias operaciones: concebir una idea, trabajar con ella, evaluarla, modificarla, justificarla y finalmente incorporarla como teoría. Por eso la pregunta clásica es demasiado compacta. Aliseda propone desplazarla hacia **lógicas de generación y evaluación**: cómo se generan candidatos y cómo se los evalúa, prueba o descarta (pp. 3–26, especialmente pp. 6–10 y 21–26).

**[LECTURA]** El movimiento es importante porque evita dos errores simétricos:

1. tratar una intuición creativa como si ya fuera conocimiento;
2. tratar la creatividad como algo tan privado que no admite ninguna disciplina.

La generación puede ser heurística, histórica o computacional; la evaluación puede ser lógica, empírica, pragmática o comparativa. No hace falta que exista un algoritmo universal para que haya reglas parciales y auditables.

**[APLICACIÓN]** En una investigación, conviene registrar cada propuesta como una secuencia y no como una conclusión única:

```text
observación inesperada
→ candidatos explicativos
→ condiciones de consistencia
→ predicciones discriminantes
→ pruebas y contraejemplos
→ actualización de la teoría de trabajo
```

Esto es más preciso que escribir “se descubrió la causa”. También encaja con la lógica de investigación de `dynamic-incident-response-es`: detectar, verificar, acotar, actuar y volver a entrar al ciclo si aparece evidencia nueva.

**[LÍMITE]** Aliseda no promete una teoría general de la creatividad humana. Su análisis formal se concentra sobre todo en problemas donde la observación puede representarse en lógica y donde la explicación se construye dentro de un marco conceptual ya disponible.

### Tres preguntas que no hay que confundir

**[FUENTE]** La obra separa tres preguntas que suelen quedar comprimidas en una sola:

- **Propósito:** ¿qué se busca cuando se habla de una lógica del descubrimiento?
- **Búsqueda:** ¿qué métodos o formalismos se intentaron?
- **Logro:** ¿qué se consiguió realmente con esos métodos?

La distancia entre la ambición inicial y el resultado obtenido es un dato metodológico, no un fracaso que haya que ocultar (pp. 8–10, 24–26).

**[APLICACIÓN]** Cada proyecto de investigación debería tener una tabla equivalente: “promesa”, “mecanismo realmente implementado”, “evidencia disponible” y “lo que todavía no queda demostrado”. Es una defensa contra la inflación de claims.

---

## 2. Las distinciones más fértiles

### 2.1 Abducción como producto y como proceso

**[FUENTE]** “Abducción” puede nombrar el producto terminado —una explicación— o el proceso que lo construye. El producto puede inspeccionarse con criterios lógicos; el proceso incluye búsqueda, orden de candidatos, memoria, hábitos y estrategia computacional (pp. 32–33).

**Por qué importa:** un buen argumento explicativo no demuestra que el camino psicológico que lo produjo haya sido bueno. Inversamente, un proceso ingenioso no garantiza que su producto sea consistente o explicativo.

**[APLICACIÓN]** Separá siempre dos artefactos:

- **Registro de generación:** qué observación disparó la búsqueda, qué candidatos aparecieron y en qué orden.
- **Objeto de evaluación:** qué hipótesis sobrevivió, qué premisas usa, qué predicciones produce y qué podría refutarla.

En `investigaciones`, esto puede vivir junto a la matriz de procedencia: una entrada para el origen de la hipótesis y otra para el argumento que permite sostenerla.

### 2.2 Abducción como construcción y como selección

**[FUENTE]** Hay una primera tarea: construir explicaciones posibles. Hay una segunda: seleccionar entre ellas. La “mejor explicación” no se obtiene solo por lógica; depende de preferencias contextuales, costo de prueba, simplicidad, disponibilidad de mediciones y propósito de la investigación (pp. 33–34, 46–51).

**[LECTURA]** Esta distinción impide que un ranking de hipótesis se disfrace de generador de hipótesis. Un sistema puede ser muy bueno explorando candidatos y muy malo eligiendo; o al revés.

**[APLICACIÓN]** No uses un único score opaco para ambas fases. Una ficha de hipótesis debería conservar al menos:

| Campo | Pregunta |
|---|---|
| Candidato | ¿Qué explicación se propone? |
| Cobertura | ¿Qué hechos explica? |
| Compatibilidad | ¿Choca con el conocimiento de fondo? |
| Minimalidad | ¿Incluye supuestos innecesarios? |
| Discriminación | ¿Qué observación la separa de sus rivales? |
| Costo | ¿Cuánto cuesta probarla? |
| Estado | Sugerida, plausible, corroborada, refutada o no determinada |

### 2.3 Abducción no es automáticamente “inferencia a la mejor explicación”

**[FUENTE]** El libro muestra que “abducción”, “inducción”, “razonamiento estadístico” e “inferencia a la mejor explicación” se solapan históricamente, pero no son sinónimos estables. Aliseda reserva el análisis formal principal para construir explicaciones posibles y deja la selección de la mejor explicación como una capa adicional (pp. 34–37, 46–51).

**[LECTURA]** El vocabulario moderno suele meter en la palabra “abducción” tres cosas distintas:

1. explicar un hecho sorprendente;
2. generalizar desde casos;
3. ordenar hipótesis por plausibilidad o probabilidad.

Si se mezclan, una conclusión estadística parece haber generado una explicación causal, o una explicación plausible parece ya confirmada.

**[APLICACIÓN]** En documentación en español, conviene usar etiquetas distintas: **generación abductiva**, **generalización inductiva**, **evaluación confirmatoria** y **selección pragmática**. Si se usa “mejor explicación”, hay que declarar el criterio de “mejor”.

### 2.4 La sorpresa no es un dato absoluto

**[FUENTE]** La sorpresa depende de una teoría de fondo. El mismo hecho puede ser inesperado para una teoría y normal para otra. Por eso una explicación abductiva siempre es relativa a un cuerpo de creencias, reglas y supuestos (pp. 30–31, 46–51, 64–75).

**[LECTURA]** La observación no llega “desnuda”: llega ya recortada por un lenguaje, instrumentos, categorías y hábitos de atención. Esto no vuelve subjetivo todo conocimiento; vuelve explícito el lugar donde puede entrar la carga teórica.

**[APLICACIÓN]** Para cada anomalía, registrar:

- qué se observó;
- contra qué expectativa fue anómalo;
- qué parte de esa expectativa es dato y qué parte es supuesto;
- qué otras teorías de fondo volverían normal el mismo hecho.

Esta es una conexión directa con el enfoque peirceano de `investigaciones/docs/02-peirce/peirce-monografia`: separar señal, interpretación y hábito de creencia.

### 2.5 La abducción es revisable, no una deducción invertida sin más

**[FUENTE]** El esquema intuitivo “se observa C; si A fuera verdadera, C sería esperable; por tanto A” no produce una consecuencia necesaria. La hipótesis queda como sugerencia, susceptible de ser derrotada por nueva evidencia (pp. 35–37).

La forma “A implica C; C; entonces A” es una reconstrucción demasiado pobre: no captura la sorpresa, la testabilidad, la economía ni el trasfondo que hace relevante la explicación.

**[APLICACIÓN]** Toda ficha de resultado debería conservar un “falsificador” explícito. Si no se puede decir qué evidencia haría caer la explicación, el estado correcto no es CONFIRMADA sino **no determinada** o **hipótesis protegida por supuestos**.

---

## 3. El núcleo operativo: qué hace prometedora a una hipótesis

**[FUENTE]** Aliseda lee en Peirce tres criterios que conviene mantener juntos:

### Explicación

La hipótesis tiene que hacer inteligible el hecho observado, no meramente coexistir con él. El requisito formal mínimo es que, agregada a la teoría de fondo, permita derivar o explicar la observación.

### Testabilidad

La hipótesis debe dejar abierta una forma de ser puesta a prueba. Su estatus inicial es el de una sugerencia, no el de un resultado.

### Economía

Debe ser posible trabajar con ella sin abrir una búsqueda infinita e indiferenciada. La economía responde tanto a recursos limitados como a la necesidad de elegir entre candidatos compatibles.

Esta tríada aparece en la lectura de Peirce que Aliseda presenta en las pp. 35–37, aunque el formalismo principal del libro no incorpora completamente la testabilidad empírica ni la economía de selección.

**[LECTURA]** La economía no es “preferir siempre lo simple”. Es una regla de administración de investigación: qué conviene investigar primero, dadas la relevancia, la probabilidad de éxito, el costo y el valor de la información.

**[APLICACIÓN]** Una priorización defendible puede separar cuatro dimensiones en vez de esconderlas en un número:

```text
valor de información
× capacidad de discriminar rivales
÷ costo de prueba
```

La fórmula es una guía conceptual, no una medición automática. Si se cuantifica, los pesos deben declararse y no presentarse como hechos descubiertos por el libro.

---

## 4. La propuesta formal del libro

### 4.1 El problema abductivo mínimo

**[FUENTE]** El libro presenta una familia de estilos de explicación abductiva. Según el estilo elegido, pueden añadirse condiciones de consistencia, contribución explicativa, minimalidad, preferencia y restricciones sintácticas. En la formulación estándar más exigente, trabaja con una teoría de fondo `Θ`, una observación o explanandum `φ` y una explicación candidata `α`, que debe:

1. junto con `Θ`, implicar `φ`;
2. ser consistente con `Θ`;
3. ser mínima según algún criterio;
4. respetar una forma sintáctica restringida, normalmente hechos atómicos o conjunciones de hechos;
5. no explicar por sí sola el explanandum, si se quiere evitar una explicación externa o trivial.

También suele exigirse que `Θ` por sí sola no implique ya `φ`; de lo contrario no hay novedad explicativa (pp. 40–42, 64–89).

En notación compacta:

```text
Θ ∪ {α} ⊨ φ
Consistente(Θ ∪ {α})
Minimal(α)
FormaPermitida(α)
Θ ⊭ φ
α ⊭ φ
```

**[LECTURA]** La minimalidad no es un detalle técnico: evita que una explicación “explique” todo porque contiene el hecho observado o porque agrega una teoría completa ad hoc.

### 4.2 Explicación no equivale a derivabilidad

**[FUENTE]** En los capítulos sobre Hempel y explicación científica, Aliseda muestra que derivar formalmente un hecho no basta para que haya una explicación buena. Una fórmula puede derivarse de sí misma, pero eso no aporta comprensión; también puede haber explicaciones estadísticas rivales que no conviene aceptar simultáneamente sin revisar las condiciones (pp. 38–39, 135–146).

**[APLICACIÓN]** En un reporte técnico, separar:

- **derivado:** qué se sigue formalmente de qué;
- **explicativo:** qué agrega una relación que responde al “por qué”;
- **relevante:** qué premisas hacen una diferencia real;
- **seleccionado:** por qué se prioriza esa explicación sobre las rivales.

Esto evita que un grafo causal o una consulta que “da match” sea tratado como explicación completa.

### 4.3 El formalismo es una familia, no una receta única

**[FUENTE]** El libro encuentra varias maneras legítimas de definir minimalidad, consistencia, restricciones sintácticas y relación de consecuencia. La abducción formal no queda fijada por un único algoritmo universal (pp. 64–94, 127–133).

**[LECTURA]** La contribución más interesante no es “este algoritmo resuelve la abducción”, sino mostrar qué decisiones escondidas hay dentro de cualquier sistema que produce explicaciones: qué cuenta como fondo, qué se puede abducir, qué se elimina por redundante, qué lógica de consecuencia se acepta y cuándo se detiene la búsqueda.

---

## 5. Tableaux semánticos: una idea técnica que merece ser reutilizada

### Qué hace un tableau

**[FUENTE]** Un tableau semántico despliega una teoría en ramas. Las ramas cerradas muestran incompatibilidad; las ramas abiertas preservan una posibilidad o un modelo parcial. Aliseda reutiliza esta estructura, originalmente asociada a demostración y refutación, para calcular explicaciones (pp. 95–134).

### La inversión productiva

**[LECTURA]** La misma estructura que sirve para demostrar que una conclusión se sigue puede servir para preguntar qué falta para cerrar o abrir una rama. La explicación se vuelve un artefacto de la búsqueda: los literales que permiten cerrar ciertas ramas o mantener abiertas otras se convierten en candidatos.

**[APLICACIÓN]** Para investigación aplicada, la idea puede traducirse sin implementar toda la lógica:

1. representar la teoría de trabajo como reglas y hechos;
2. agregar la observación;
3. localizar las incompatibilidades o huecos;
4. rastrear qué premisas participan en cada rama;
5. producir candidatos de explicación ligados a ese rastro;
6. eliminar candidatos inconsistentes o redundantes;
7. conservar las ramas alternativas en vez de colapsarlas prematuramente.

**[LÍMITE]** Una rama abierta representa una posibilidad o modelo formal, no una causa real confirmada. El tratamiento computacional del libro se apoya principalmente en formulaciones proposicionales; en primer orden pueden aparecer ramas infinitas y problemas de semidecidibilidad. Además, la explicación estadística requiere formalismos adicionales y no queda resuelta por los tableaux estándar (pp. 118–129, 135–146).

### Una contribución técnica especialmente reutilizable: el historial de una rama

**[FUENTE]** En el capítulo 8, cada ocurrencia de una fórmula en una rama conserva una historia que permite rastrearla hasta su origen en la teoría. Esto hace posible distinguir entre retirar una fórmula completa y modificar solamente el subcomponente que genera el conflicto (pp. 188–196).

**[APLICACIÓN]** Este principio se parece mucho a una matriz de procedencia de evidencia: no alcanza con saber que una conclusión falló; hay que poder señalar qué premisa, subpremisa o transformación la hizo fallar.

---

## 6. Dos tipos de sorpresa: novedad y anomalía

**[FUENTE]** La obra diferencia al menos dos situaciones epistemológicas:

- **Novedad:** la teoría no implica la observación ni su negación. Hay que incorporar el hecho junto con una explicación.
- **Anomalía:** la teoría conduce a la negación o entra en conflicto con el hecho observado. Antes de explicar, hay que revisar o contraer parte de la teoría.

Esto aparece con claridad en la discusión de expansión y revisión abductivas (pp. 179–200).

**[LECTURA]** “No coincide con el modelo” no identifica por sí solo si falta información o si el modelo está equivocado. Son operaciones distintas:

```text
novedad   → construir explicación → expandir la teoría
anomalía  → reparar/revisar teoría → construir explicación → incorporar
```

**[APLICACIÓN]** En un sistema de investigación o respuesta a incidentes, clasificar el evento antes de actuar:

| Estado del modelo | Pregunta | Acción epistemológica |
|---|---|---|
| Novedad | ¿El modelo no esperaba este dato, pero tampoco lo prohibía? | Buscar qué premisa adicional lo hace inteligible |
| Anomalía | ¿El modelo esperaba lo contrario? | Revisar premisas, sensores, definiciones o contexto |
| Falla de representación | ¿El lenguaje no distingue dos fenómenos? | Crear una distinción conceptual antes de forzar una explicación |

Esto conecta con `dynamic-incident-response-es`: un IOC nuevo no siempre implica compromiso; puede ser una novedad que requiere contexto. Una contradicción entre telemetría y teoría de caso exige revisar el modelo, no solamente agregar una etiqueta.

---

## 7. [LECTURA] Para agentes, explicar también es cambiar la teoría

### La explicación no se agrega siempre sobre un fondo intacto

**[FUENTE]** En el ejemplo médico final, una observación nueva puede ser compatible con la teoría en sentido lógico pero no ser explicable con alta probabilidad mientras se mantengan ciertas reglas estadísticas. La solución exige revisar la teoría de fondo y luego agregar la explicación (pp. 197–199).

**[LECTURA]** Una explicación no es solamente “añadir una causa”. A veces hay que modificar la regla que hacía imposible o demasiado improbable la observación. Esta es una diferencia profunda entre una base de conocimiento que acumula hechos y una base que aprende.

### Revisión local y global

**[FUENTE]** El libro compara dos estrategias:

- **Global:** eliminar la fórmula completa que participa en la contradicción.
- **Local:** modificar únicamente el subcomponente que abrió la contradicción, conservando el resto de la fórmula cuando sea posible.

La estrategia local puede conservar más información, pero no siempre es equivalente a la global ni siempre resulta más apropiada (pp. 188–196, 199–200).

**[APLICACIÓN]** Para una base de conocimiento de investigación, esto ofrece una regla práctica:

- si una afirmación compuesta falla solo en una condición, no borres automáticamente toda la afirmación;
- marca el componente en conflicto;
- conserva el resto como hipótesis o alcance válido;
- registra si la reparación es local, global o conceptual.

### Cambio de lenguaje

**[FUENTE]** Cuando la contradicción proviene de que un mismo término mezcla dos sentidos, Aliseda propone introducir una distinción en el vocabulario —por ejemplo, separar dos variantes de un mismo predicado— y volver a calcular las explicaciones (pp. 193–195).

**[LECTURA]** Esta es una salida contra la falsa dicotomía “borrar un dato o declarar inconsistencia”. A veces el problema no está en los hechos sino en que el lenguaje los obliga a compartir una categoría.

**[APLICACIÓN]** En `investigaciones`, esto justifica registrar explícitamente:

- término original;
- sentidos que se estaban mezclando;
- distinción introducida;
- qué evidencia habilita la separación;
- qué conclusiones dejan de ser válidas después de separar los sentidos.

**[LÍMITE]** El libro reconoce que el cambio conceptual es un problema mayor y no ofrece una teoría completa para generarlo. La formalización de nuevas categorías queda como agenda abierta.

---

## 8. Progreso empírico: una teoría mejora también por lo que no puede explicar

**[FUENTE]** El capítulo 6, apoyado en la propuesta de Kuipers, trata el progreso como evaluación de éxitos, problemas y lagunas de una teoría. Una teoría mejor no es solamente la que acumula confirmaciones: también puede ser la que reduce fallas o cubre lagunas de la anterior (pp. 153–165).

**[LECTURA]** Esto cambia el criterio de avance. Un sistema puede mejorar aunque no produzca más “aciertos” visibles, si:

- explicita antes un límite;
- identifica una clase de casos que no cubría;
- distingue un fallo propio de una observación fuera de alcance;
- conserva los éxitos previos al reparar el modelo.

**[APLICACIÓN]** Una evaluación de investigación debería tener tres columnas separadas:

| Resultado | Pregunta |
|---|---|
| Éxito | ¿Qué observaciones explica correctamente? |
| Problema | ¿Qué observaciones contradicen o degradan la teoría? |
| Laguna | ¿Qué observaciones quedan sin explicación, sin ser contradichas? |

No mezclar problema y laguna es crucial: una ausencia de explicación no equivale a refutación.

Esto puede enriquecer el `registro-cobertura.md` del repo de incident response: no solo “capítulo cubierto/no cubierto”, sino qué afirmaciones quedaron sustentadas, cuáles presentan tensión y cuáles siguen siendo huecos.

---

## 9. Pragmatismo: la creencia como disposición para actuar

**[FUENTE]** En el capítulo 7, Aliseda conecta abducción con el pragmatismo de Peirce. La duda aparece cuando una expectativa habitual se rompe; la investigación busca transformar esa duda en una creencia provisional que oriente la acción. El significado de una idea se relaciona con sus consecuencias prácticas concebibles, no con una definición aislada (pp. 167–177).

**[LECTURA]** Una hipótesis no vale únicamente por describir el pasado. También vale por ordenar qué haríamos después y qué observación esperamos si es correcta.

**[APLICACIÓN]** Toda hipótesis importante debería terminar en una sección “consecuencia operativa”:

- si fuera correcta, ¿qué decisión habilita?
- ¿qué acción sería prematura?
- ¿qué dato cambia el plan?
- ¿qué riesgo introduce actuar como si fuera verdadera?

Esto convierte la investigación en un sistema de decisiones revisables, no en un archivo de explicaciones retrospectivas.

**[LÍMITE]** El pragmatismo no convierte utilidad en verdad. Una explicación útil puede seguir siendo falsa; la utilidad orienta la investigación y la prueba, no reemplaza la prueba.

---

## 10. Epistemología dinámica: la explicación como transición de duda a creencia

**[FUENTE]** En el capítulo 8, la abducción se modela como cambio epistémico. La novedad produce expansión; la anomalía produce revisión; ambas requieren conservar consistencia y justificar las creencias incorporadas. Aliseda sostiene que un modelo procedimental representa mejor la actividad que una lista estática de postulados (pp. 179–200).

**[LECTURA]** La unidad relevante no es “la base de conocimiento” como objeto congelado, sino una transición trazable:

```text
estado anterior
→ observación nueva
→ conflicto o hueco detectado
→ operación de revisión
→ explicación incorporada
→ nuevo estado y justificación
```

**[APLICACIÓN]** Para agentes, esto sugiere que la memoria no debería guardar solo el estado final. Debe guardar el delta epistemológico: qué cambió, por qué, qué fue retirado, qué quedó abierto y qué evidencia justificaría volver atrás.

### La advertencia sobre la no determinación

**[FUENTE]** Las operaciones de revisión son no deterministas: distintas elecciones de fórmulas a retirar pueden producir distintas explicaciones. Para orientar la elección haría falta una relación de entrenchment o prioridad —qué creencias son más centrales y cuáles más sacrificables—, algo que el libro deja para trabajo futuro (pp. 199–200).

**[APLICACIÓN]** Un agente que no expone esa elección no es neutral: está imponiendo una jerarquía oculta. Toda revisión automática debería registrar:

- las alternativas consideradas;
- la prioridad usada;
- qué se preservó;
- qué se sacrificó;
- por qué otra revisión compatible no fue elegida.

---

## 11. Las ideas que mejor dialogan con tus repos

### Con `dynamic-incident-response-es`

1. **Detectar no es verificar.** La separación entre observación y explicación abductiva respalda mantener `Detect` separado de `Verify and Triage`.
2. **El alcance es una operación epistemológica.** `Scope` no es una tarea administrativa: redefine qué hipótesis siguen siendo explicaciones posibles.
3. **El loop de acciones necesita un loop de hipótesis.** Contener o erradicar cambia el estado del mundo; cada cambio puede convertir una explicación en anomalía o producir una novedad.
4. **Debrief como actualización de teoría.** No alcanza con listar lecciones: hay que indicar qué regla, supuesto o modelo de detección cambió.
5. **La coordinación con decisores debe transportar incertidumbre.** Una decisión operativa debe incluir el estado de la hipótesis, su alcance y el falsificador; no solo una etiqueta de severidad.

### Con `investigaciones`

1. **Peirce deja de ser solo marco filosófico.** Aliseda ofrece el puente técnico: `Θ`, `φ`, `α`, consistencia, minimalidad y operaciones de revisión.
2. **La matriz de procedencia puede registrar transiciones.** Agregar una columna “operación epistemológica” —generación, expansión, contracción, revisión, cambio de vocabulario— haría visible cómo viaja una afirmación.
3. **La semiótica y la abducción no deben colapsarse.** Un log o hash puede ser una señal auténtica sin que la interpretación causal derivada sea correcta.
4. **La teoría de grafos puede representar rivales.** Un grafo de dependencias no debería tener solo un camino ganador: conviene mantener ramas de explicación, premisas compartidas y puntos de divergencia.
5. **La investigación forense necesita estados de no determinación.** Cuando varias explicaciones son consistentes y no hay prueba discriminante, la salida honesta es “no determinado”, no la que tenga mejor narrativa.

---

## 12. Qué leer con más atención en el PDF

Esta es una ruta selectiva para leer el libro completo sin tratarlo como un manual lineal.

### Tramo A — Cambiar la pregunta

- **pp. 3–26:** historia de la “lógica del descubrimiento”, análisis/síntesis, Popper y Simon, y reemplazo por generación/evaluación.
- **Pregunta:** ¿qué parte del proceso que llamás “descubrimiento” querés formalizar: generar, seleccionar, probar o revisar?

### Tramo B — Fijar el vocabulario

- **pp. 27–51:** ejemplos, Peirce, producto/proceso, construcción/selección y abducción/inducción.
- **Pregunta:** ¿tu sistema produce candidatos, los ordena o hace ambas cosas sin declararlo?

### Tramo C — Entender el esqueleto formal

- **pp. 53–94:** consecuencia, consistencia, minimalidad, explicación abductiva y restricciones estructurales.
- **Pregunta:** ¿qué hace que una explicación sea no trivial, y qué premisas quedan excluidas por redundancia?

### Tramo D — Ver el mecanismo

- **pp. 95–134:** tableaux, computación de abducciones, explicaciones atómicas/conjuntivas/disyuntivas, primer orden y límites de decidibilidad.
- **Pregunta:** ¿qué rastros del algoritmo permiten reconstruir el origen de una hipótesis?

### Tramo E — Probar contra explicación científica

- **pp. 135–165:** Hempel, explicación estadística, minimalidad específica y progreso empírico.
- **Pregunta:** ¿qué diferencia hay entre que una teoría derive un hecho y que explique por qué ese hecho ocurrió?

### Tramo F — De la hipótesis al cambio de sistema

- **pp. 167–200:** pragmatismo, duda, expansión, revisión, contracción global/local y cambio de lenguaje.
- **Pregunta:** ¿qué se modifica cuando la observación no cabe: un dato, una regla, una categoría o la teoría completa?

---

## 13. Lo que el libro no autoriza a afirmar

Este apartado es deliberadamente restrictivo.

- No autoriza a decir que toda creatividad científica es algorítmica.
- No autoriza a equiparar abducción con probabilidad bayesiana o con inferencia a la mejor explicación.
- No autoriza a llamar “mejor” a una explicación sin declarar el criterio de selección.
- No autoriza a llamar confirmada a una hipótesis solo porque explica un hecho.
- No autoriza a ignorar la teoría de fondo: una explicación fuera de contexto no tiene el mismo valor.
- No autoriza a borrar hipótesis rivales porque una de ellas sea narrativamente más elegante.
- No autoriza a suponer que una revisión tiene una salida única.
- No autoriza a generalizar los algoritmos de tableaux a todo razonamiento cotidiano, causal o conceptual.
- No resuelve de manera completa la creación de nuevos conceptos.
- No ofrece una evaluación contemporánea de sistemas generativos, agentes autónomos o modelos de lenguaje; esas conexiones son aplicaciones posteriores.

---

## 14. Agenda de investigación derivada

Estas preguntas son propuestas de trabajo, no conclusiones del libro.

1. **Hipótesis rivales con procedencia:** ¿se puede mantener un árbol de hipótesis donde cada rama conserve sus premisas, falsificadores y costo de prueba?
2. **Revisión local en incident response:** ¿qué parte de una regla de detección puede corregirse sin invalidar todos sus éxitos previos?
3. **Novedad versus anomalía en agentes:** ¿cómo distinguir un dato no previsto de un dato que contradice una expectativa explícita?
4. **Cambio de vocabulario:** ¿qué patrones indican que dos conceptos fueron fusionados por el esquema de datos y no por el mundo observado?
5. **Economía auditable:** ¿cómo priorizar pruebas por valor de información sin ocultar preferencias subjetivas dentro de un score?
6. **Narrativa fuera de la decisión:** ¿puede un narrador explicar una hipótesis sellada sin alterar su estado, alcance o confianza?
7. **Memoria como teoría revisable:** ¿qué formato conserva no solo la creencia actual sino las razones por las que fue incorporada y las condiciones para retirarla?
8. **Progreso por reducción de lagunas:** ¿cómo medir que una nueva versión de un sistema explica más clases de casos sin inflar la tasa de falsos positivos?
9. **No determinación como salida de primera clase:** ¿qué interfaz y qué lenguaje operativo necesita una organización para aceptar “todavía no determinado” sin convertirlo en fracaso?
10. **Prueba adversarial:** para cada hipótesis priorizada, ¿qué explicación benigna o rival tiene que sobrevivir antes de actuar?

---

## 15. Ficha de trabajo reutilizable

```markdown
## Ficha de hipótesis

### Observación
- Qué se observó:
- Fuente y timestamp:
- Por qué resulta sorprendente respecto de la teoría actual:

### Teoría de fondo
- Hechos:
- Reglas:
- Supuestos:
- Vocabulario y definiciones:

### Explicación candidata
- Hipótesis:
- Tipo: novedad / anomalía / vacío de representación
- Qué explica:
- Qué no explica:

### Explicaciones rivales
1.
2.
3.

### Evaluación
- Consistente con la teoría de fondo: sí / no / desconocido
- Justificación de minimalidad:
- Predicción discriminante:
- Prueba de falsación más barata:
- Razón económica para priorizarla:

### Estado epistémico
- Sugerida / plausible / corroborada / refutada / no determinada
- Alcance:
- Confianza:
- Falsificador:

### Cambio de teoría
- Sin cambio / expansión / contracción local / contracción global / revisión del vocabulario
- Qué se preservó:
- Qué se retiró o debilitó:
- Por qué se seleccionó esta operación:

### Consecuencia operativa
- Si se actúa sobre esta hipótesis:
- Riesgo residual:
- Condición de reingreso al ciclo:
```

---

## 16. Veredicto de lectura

La contribución más reusable de Aliseda no es una fórmula aislada para “adivinar causas”. Es una arquitectura de investigación: separar la generación de la selección, hacer explícitos los criterios de consistencia y minimalidad cuando el estilo abductivo elegido los requiere, mantener visibles las explicaciones rivales mientras se evalúan, distinguir novedad de anomalía y modelar la incorporación de conocimiento como una revisión trazable de la teoría de fondo.

Su límite más importante es igualmente productivo: el formalismo funciona mejor cuando el lenguaje, las reglas y el espacio de hipótesis ya están relativamente definidos. Cuando el problema exige inventar nuevas categorías, reinterpretar los conceptos o elegir entre explicaciones con el mismo soporte, el libro no ofrece una solución cerrada. Ahí empieza una agenda propia de investigación.

**Estado de esta curaduría:** lectura completa del texto extraíble del PDF de 245 páginas; selección bibliográfica contrastada contra las secciones y páginas indicadas. Las aplicaciones a los repos no son afirmaciones de Aliseda y deben tratarse como propuestas de diseño, no como resultados empíricos.
