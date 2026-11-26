# README de entrega · Guía 1 · Modelo conceptual · Producto 1

Ruta de entrega en mi fork:
`02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P1-coffeecol/`

---

## 1. Datos de la entrega

- **Producto:** P1 plan de análisis y casos de uso
- **Usuario de GitHub del autor:** `@Juxnmp`
- **Caso de estudio:** **CoffeeCol / Tantico Café** — Plataforma web de comercio electrónico y fidelización por puntos para café especial del departamento del Huila (repositorio técnico del proyecto: `https://github.com/estiben08/cafe`).
- **Trabajo en equipo del año:** Sí (Equipo del proyecto formativo **CoffeeCol / Tantico Café** de la ficha 3413974; el insumo SRS y el código base fueron trabajados en equipo, mientras que la caracterización, comparación de metodologías, plan de análisis, matriz RF → CU y el rediseño del diagrama de casos de uso con relaciones `<<include>>` y `<<extend>>` de esta carpeta son **mi trabajo individual**).

## 2. Qué reutilicé

| Artefacto | Ruta original en mi fork (semana) | ¿Lo hice solo o en equipo? |
|---|---|---|
| Normativa y alcance inicial del proyecto CoffeeCol | `03-execute/14-week/02-optional-activity/CoffeeCol_Normativa.docx` | En equipo (proyecto formativo CoffeeCol) |
| Presentación y caracterización funcional de CoffeeCol | `03-execute/14-week/02-optional-activity/CoffeeCol_Presentacion.pptx` | En equipo (proyecto formativo CoffeeCol) |
| Diagrama preliminar de casos de uso y documento base UML | `03-execute/15-week/02-optional-activity/Diagrama_casos.svg` y `casos de usos.docx` | En equipo (semana 15) |
| Especificación de Requisitos de Software (SRS IEEE 830 con 54 RF, 22 RNF, 16 HU y 10 CU) y código real PHP/MySQL/Firebase | Repositorio del proyecto `https://github.com/estiben08/cafe` (`api/`, `includes/`, `admin/`) | En equipo (proyecto formativo CoffeeCol) |

## 3. Qué ajusté

| # | Artefacto | Qué cambié y por qué | Enlace al commit |
|---|---|---|---|
| 1 | **Diagrama de casos de uso UML** (`04-diagrama-casos-uso.drawio` y `.svg`) | En el diagrama preliminar del SRS solo había 10 casos de uso y dos relaciones `<<include>>` simples sin relaciones `<<extend>>` ni actores secundarios. Ajusté el diagrama a **15 casos de uso** con nombres estrictos «Verbo + Objeto», frontera explícita del sistema, actor secundario `Servicio Google Firebase Auth`, **3 relaciones `<<include>>`** (`CU-03 -> CU-13`, `CU-10 -> CU-09`, `CU-11 -> CU-09`) y **2 relaciones `<<extend>>`** con puntos de extensión explícitos (`CU-14 -> CU-06` para el bono anual de cumpleaños `RF-039` y `CU-15 -> CU-03` para aplicar cupón `RF-041`), mejorando el criterio **C4** de `Rubricas_G1.md`. | [Ver historial de commits de la carpeta](https://github.com/Juxnmp/ADSO-3413974/commits/main/02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P1-coffeecol) |
| 2 | **Agrupación de operaciones CRUD por objetivo de negocio** (`03-matriz-requisito-caso-uso.md` y `04-diagrama-casos-uso.md`) | En lugar de dejar operaciones técnicas sueltas (crear producto, borrar producto, activar anuncio), agrupé los CRUD administrativos en objetivos de negocio reales (`CU-10 Gestionar catálogo de productos y anuncios` y `CU-11 Gestionar estado de pedidos y clientes`) conforme a la regla de arbitraje 1 de `Rubricas_G1.md`, mejorando los criterios **C3 y C4**. | [Ver historial de commits de la carpeta](https://github.com/Juxnmp/ADSO-3413974/commits/main/02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P1-coffeecol) |
| 3 | **Trazabilidad completa de los 54 RF y separación explícita de los 22 RNF** (`03-matriz-requisito-caso-uso.md`) | En el documento inicial los requisitos estaban listados por tablas sin mapear cada RF a su caso de uso. Construí la matriz completa cubriendo **51 de 54 RF (94,4 %)**, justificando los 3 requisitos visuales restantes (`RF-001`, `RF-009`, `RF-010`) y separando los 22 RNF por categoría ISO/IEC 25010 para cumplir el nivel 100 % del criterio **C3**. | [Ver historial de commits de la carpeta](https://github.com/Juxnmp/ADSO-3413974/commits/main/02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P1-coffeecol) |

## 4. Qué construí nuevo

- **Caracterización de la solución en los 4 aspectos obligatorios** (tipo de proyecto, equipo de 3 personas, estabilidad moderada de requisitos y disponibilidad semanal de la contraparte) en [`01-caracterizacion-y-metodologia.md`](./01-caracterizacion-y-metodologia.md).
- **Comparación multicriterio de 4 metodologías (Scrum, XP, RUP y RAD)** y justificación de la selección híbrida **Scrum + Kanban** en [`01-caracterizacion-y-metodologia.md`](./01-caracterizacion-y-metodologia.md).
- **Plan de 8 actividades de análisis priorizadas (MoSCoW)** con responsable, fechas, entregables y diagrama de Gantt en [`02-plan-actividades-analisis.md`](./02-plan-actividades-analisis.md).
- **Fuente editable `.drawio` y exportación vectorial `.svg`** del diagrama de casos de uso con tabla de justificación línea por línea de cada relación en [`04-diagrama-casos-uso.md`](./04-diagrama-casos-uso.md).

## 5. Artefactos entregados

**Producto 1**

- [x] Caracterización de la solución: [`01-caracterizacion-y-metodologia.md`](./01-caracterizacion-y-metodologia.md)
- [x] Comparación de metodologías y selección justificada: [`01-caracterizacion-y-metodologia.md`](./01-caracterizacion-y-metodologia.md)
- [x] Plan de actividades, cronograma y entregables: [`02-plan-actividades-analisis.md`](./02-plan-actividades-analisis.md)
- [x] Diagrama de casos de uso (fuente editable): [`04-diagrama-casos-uso.drawio`](./04-diagrama-casos-uso.drawio) y [`04-diagrama-casos-uso.md`](./04-diagrama-casos-uso.md)
- [x] Diagrama de casos de uso (imagen): [`04-diagrama-casos-uso.svg`](./04-diagrama-casos-uso.svg)
- [x] Matriz requisito → caso de uso: [`03-matriz-requisito-caso-uso.md`](./03-matriz-requisito-caso-uso.md)

## 6. Declaración de autoría

- [x] Declaro que el ajuste y lo construido nuevo en esta carpeta es **mi trabajo individual**.
- [x] Declaro que lo que tomé de mi equipo o de otra fuente está identificado en la sección 2.
- [x] Entiendo que el sábado 28 de noviembre de 2026 el instructor me hará **3 preguntas orales** sobre mis productos (una del producto 1, una del producto 2 y una tercera a su elección) y que, si respondo bien menos de 2, el producto sobre el que fallé queda con tope de 50.

Firma (usuario de GitHub y fecha): `@Juxnmp` · `2026-11-26`

## 7. Uso de inteligencia artificial

| Herramienta | Para qué la usé | Qué verifiqué o corregí yo |
|---|---|---|
| Asistente de IA en Antigravity IDE (Claude / Gemini) | Apoyo en la estructuración de tablas Markdown, generación del trazado XML/SVG del diagrama de casos de uso y revisión de cobertura de los 54 RF del SRS de CoffeeCol. | Verifiqué que los 54 RF y 22 RNF coincidieran exactamente con el SRS real de CoffeeCol y el código de `estiben08/cafe` (`orders.php`, `recompensas.php`, `auth_helper.php`), validé la dirección correcta de las flechas `<<include>>` y `<<extend>>` según la sección 7 de la rúbrica y comprobé que no se fragmentaran los CRUD sin justificación. |

## 8. Autocontrol antes del push

- [x] Hice commits propios en al menos 2 días distintos entre la publicación de la guía (sábado 21 de noviembre de 2026) y la entrega.
- [x] No subí el marco documental del instructor, plantillas sin diligenciar ni archivos de otras personas.
- [x] Hice `push` y comprobé en GitHub que la carpeta está publicada.
