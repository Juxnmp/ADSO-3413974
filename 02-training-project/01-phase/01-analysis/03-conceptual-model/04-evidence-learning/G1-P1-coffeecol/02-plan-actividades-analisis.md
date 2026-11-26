# Plan de Actividades de Análisis, Cronograma y Entregables · CoffeeCol / Tantico Café

De acuerdo con la metodología seleccionada (**Scrum + Kanban con modelado UML ligero**, criterio C2 · RAP 592375), el proceso de análisis del sistema **CoffeeCol / Tantico Café** se estructura en **ocho (8) actividades priorizadas** (superando el mínimo exigible de 6 actividades), distribuidas en dos iteraciones de análisis y verificación, cada una con prioridad MoSCoW, responsable identificado por su usuario de GitHub, fecha de ejecución y entregable verificable.

## 1. Cronograma y matriz de actividades de análisis (Artefacto c)

| ID | Fase / Iteración Scrum-Kanban | Actividad de análisis | Prioridad (MoSCoW) | Responsable (GitHub) | Fecha inicio | Fecha fin | Entregable verificable |
|---|---|---|---|---|---|---|---|
| **AA-01** | Sprint 0 · Descubrimiento | **Levantamiento de información y caracterización del dominio cafetero:** entrevistas con la contraparte (*Tantico Café*), identificación de los 3 actores (*Visitante, Cliente Registrado, Administrador*) y definición del alcance de los 10 módulos funcionales. | **Must Have (Alta)** | `@Juxnmp` (con apoyo de `@estiben08`) | 2026-10-05 | 2026-10-12 | Documento de alcance, normativa interna (`CoffeeCol_Normativa.docx`) y caracterización de la solución (`01-caracterizacion-y-metodologia.md`). |
| **AA-02** | Sprint 0 · Especificación SRS | **Elicitación y clasificación de requisitos funcionales y no funcionales (IEEE 830-1998):** redacción de las 16 Historias de Usuario (HU-01 a HU-16), los 54 Requisitos Funcionales (RF-001 a RF-054) y los 22 Requisitos No Funcionales (RNF-001 a RNF-022 bajo ISO/IEC 25010). | **Must Have (Alta)** | `@Juxnmp` | 2026-10-13 | 2026-10-29 | Especificación de Requisitos de Software SRS (`SRS_CoffeeCol_TanticoCafe.docx`) revisada colaborativamente. |
| **AA-03** | Sprint 1 · Modelado Funcional | **Construcción de la matriz Requisito → Caso de Uso y modelado del Diagrama de Casos de Uso UML:** agrupación de los 54 RF en 12 casos de uso orientados a objetivos del actor, definición de frontera del sistema, actores primarios/secundarios y relaciones `<<include>>`, `<<extend>>` y generalización. | **Must Have (Alta)** | `@Juxnmp` | 2026-11-21 | 2026-11-24 | Matriz RF → CU (`03-matriz-requisito-caso-uso.md`) y Diagrama UML editable e imagen (`04-diagrama-casos-uso.drawio` y `.svg`). |
| **AA-04** | Sprint 1 · Detalle Conductual | **Elaboración de plantillas extendidas de casos de uso críticos:** especificación narrativa sin detalles tecnológicos (mínimo 6 pasos en flujo principal, flujos alternos y excepciones de negocio) para autenticación (CU-01), checkout de pedido (CU-03) y canje de recompensas (CU-05). | **Must Have (Alta)** | `@Juxnmp` | 2026-11-24 | 2026-11-25 | Tres plantillas extendidas bajo formato del Anexo A (`G1-P2-coffeecol/02-plantillas-casos-uso-extendidas.md`). |
| **AA-05** | Sprint 1 · Flujo de Procesos | **Modelado de diagramas de actividades UML con calles (*swimlanes*) y guardas:** representación gráfica de los flujos principales, alternos, excepciones y concurrencia para el proceso de compra/checkout (CU-03) y el canje de puntos de fidelización (CU-05). | **Must Have (Alta)** | `@Juxnmp` | 2026-11-25 | 2026-11-26 | Dos diagramas de actividades con fuente editable e imagen (`G1-P2-coffeecol/01-diagramas-actividades.md`, `.drawio` y `.svg`). |
| **AA-06** | Sprint 2 · Modelado Conceptual y Datos | **Abstracción del Modelo de Dominio y diseño del Modelo Entidad-Relación (MER):** identificación de 10 clases conceptuales de negocio (con generalización y clases de asociación, sin métodos ni claves foráneas) y 9 entidades de datos en notación Pata de Gallo con entidades asociativas para relaciones N:M. | **Must Have (Alta)** | `@Juxnmp` | 2026-11-26 | 2026-11-26 | Modelo de dominio (`03-modelo-dominio.drawio`/`.svg`) y MER (`04-modelo-entidad-relacion.drawio`/`.svg`) en `G1-P2-coffeecol/`. |
| **AA-07** | Sprint 2 · Prototipado Funcional | **Diseño y rotulación del prototipo inicial (mockups) alineado a casos de uso:** estructuración de 4 pantallas clave rotuladas con el caso de uso que atienden (CU-01 Login, CU-02 Catálogo, CU-03 Carrito/Checkout y CU-05 Club de Puntos Tantico) para validación con el cliente. | **Should Have (Media-Alta)** | `@Juxnmp` (base visual de equipo) | 2026-11-26 | 2026-11-26 | Documento y vistas de prototipo rotulado (`G1-P2-coffeecol/05-prototipo-mockups.md`). |
| **AA-08** | Sprint 2 · Verificación y Trazabilidad | **Aplicación de lista de chequeo, corrección de hallazgos e informe final de análisis:** evaluación de 18 criterios verificables (Anexo B), registro y corrección de 6 hallazgos con Antes/Después (Anexo D), segunda verificación y matriz de trazabilidad completa RF → CU → Actividad → Plantilla → Dominio → MER → Pantalla (Anexo C). | **Must Have (Alta)** | `@Juxnmp` | 2026-11-26 | 2026-11-27 | Lista de chequeo, registro de ajustes, informe de análisis y matriz de trazabilidad en `G1-P2-coffeecol/`. |

---

## 2. Diagrama de Gantt del Plan de Análisis (Mermaid)

```mermaid
gantt
    title Cronograma de Actividades de Análisis · CoffeeCol / Tantico Café
    dateFormat  YYYY-MM-DD
    section Sprint 0: SRS Base
    AA-01 Levantamiento y caracterización      :done, aa1, 2026-10-05, 2026-10-12
    AA-02 Especificación SRS IEEE 830 (54 RF)  :done, aa2, 2026-10-13, 2026-10-29
    section Sprint 1: Casos de Uso y Flujos
    AA-03 Matriz RF->CU y Diagrama Casos Uso   :done, aa3, 2026-11-21, 2026-11-24
    AA-04 Plantillas extendidas CU-01/03/05    :done, aa4, 2026-11-24, 2026-11-25
    AA-05 Diagramas de actividades UML         :done, aa5, 2026-11-25, 2026-11-26
    section Sprint 2: Dominio, MER y QA
    AA-06 Modelo de Dominio y MER              :active, aa6, 2026-11-26, 2026-11-26
    AA-07 Prototipo inicial rotulado por CU    :active, aa7, 2026-11-26, 2026-11-26
    AA-08 Lista chequeo, ajustes e informe     :aa8, 2026-11-26, 2026-11-27
```

## 3. Articulación del plan con el tablero Kanban del proyecto

De acuerdo con la práctica híbrida adoptada, cada actividad del plan (`AA-01` a `AA-08`) atraviesa las cinco columnas del tablero Kanban de CoffeeCol (*Backlog / Historias → Por Hacer → En Proceso → En Pruebas QA → Terminado*). Ningún artefacto de análisis pasa a la columna *Terminado* ni habilita el diseño arquitectónico (Guía 2) sin haber superado la verificación de la lista de chequeo (actividad `AA-08`), garantizando coherencia de nombres entre los casos de uso, las plantillas extendidas, el modelo de dominio y el modelo entidad-relación.
