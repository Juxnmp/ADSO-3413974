# README de entrega · Guía 1 · Modelo conceptual · Producto 2

Ruta de entrega en mi fork:
`02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/`

---

## 1. Datos de la entrega

- **Producto:** P2 modelo de análisis y verificación
- **Usuario de GitHub del autor:** `@Juxnmp`
- **Caso de estudio:** **CoffeeCol / Tantico Café** — Plataforma web de comercio electrónico y fidelización por puntos para café especial del departamento del Huila (repositorio del proyecto: `https://github.com/estiben08/cafe`).
- **Trabajo en equipo del año:** Sí (Equipo de 3 aprendices del proyecto formativo **CoffeeCol / Tantico Café** de la ficha 3413974: `@Juxnmp`, `@estiben08` y `@joanvargas130204`. El SRS en `02-requirements/04-evidence-learning/SRS_CoffeeCol_IEEE830_SENA_ADSO.docx` y el repositorio `estiben08/cafe` son del equipo; los diagramas de actividades con guardas y concurrencia *Fork/Join*, las 3 plantillas extendidas sin detalles de implementación, el modelo de dominio de 11 clases, el MER de 10 entidades en notación Pata de Gallo, la lista de chequeo de 18 criterios, el registro de 6 hallazgos corregidos, el informe de análisis, la matriz de trazabilidad del 100 % (54/54 RF) y el script verificador `verificar_consistencia_g1.py` de esta carpeta son **mi trabajo individual**).

## 2. Qué reutilicé

| Artefacto | Ruta original en mi fork (semana) | ¿Lo hice solo o en equipo? |
|---|---|---|
| Prototipo preliminar de pantallas (Mockups) | `03-execute/14-week/02-optional-activity/CoffeeCol_Mockup.pptx` | En equipo (semana 14) |
| Diagrama preliminar de clases y casos de uso | `03-execute/15-week/02-optional-activity/Diagram De Clases.pdf`, `Diagrama_UML.svg` y `casos de usos.docx` | En equipo (semana 15) |
| SRS IEEE 830 y esquema SQL base con reglas reales de pedidos, puntos y recompensas | `02-training-project/01-phase/01-analysis/02-requirements/04-evidence-learning/SRS_CoffeeCol_IEEE830_SENA_ADSO.docx` y `https://github.com/estiben08/cafe` (`api/coffeecol.sql`, `api/orders.php`, `api/recompensas.php`) | En equipo (`@Juxnmp`, `@estiben08`, `@joanvargas130204`) |

## 3. Qué ajusté

| # | Artefacto | Qué cambié y por qué | Enlace al commit |
|---|---|---|---|
| 1 | **Plantillas extendidas de casos de uso** (`02-plantillas-casos-uso-extendidas.md`) | En el SRS original las fichas de casos de uso mencionaban detalles de implementación (`loginu.php`, `orders.php`, `guardar_usuario.php`, `MySQL`). Reescribí las plantillas de `CU-01`, `CU-03` y `CU-05` bajo el Anexo A con 7 a 8 pasos de intención pura de negocio, flujos alternos (`3a`, `4a`) y excepciones (`2b`, `4b`, `5b`, `6b`) sincronizados 1 a 1 con los diagramas de actividades, cumpliendo el criterio **C2** y las reglas de arbitraje 3, 4 y 10 de `Rubricas_G1.md`. | Commit inicial [`723a66c`](https://github.com/Juxnmp/ADSO-3413974/commit/723a66c) y actualización Día 2 en [historial de la carpeta](https://github.com/Juxnmp/ADSO-3413974/commits/main/02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol) |
| 2 | **Modelo de Dominio Conceptual** (`03-modelo-dominio.drawio`, `.svg`, `.png` y `.md`) | El diagrama de clases preliminar de la semana 15 mezclaba métodos y llaves foráneas (`usuario_id`, `pedido_id`) y no incluía la clase `Recompensa` (que estaba hardcodeada en `api/recompensas.php`). Construí un modelo de dominio puro de **11 clases conceptuales** sin métodos ni FK, con generalización (`Usuario -> ClienteRegistrado / Administrador`) y clase de asociación (`DetallePedido`), cumpliendo el criterio **C3**. | Commit [`723a66c`](https://github.com/Juxnmp/ADSO-3413974/commit/723a66c) |
| 3 | **Modelo Entidad-Relación (MER) y Prototipo rotulado** (`04-modelo-entidad-relacion.svg`, `.png` y `05-prototipo-mockups.md`) | En `api/coffeecol.sql` original la tabla `pedido_items` no tenía restricciones `FOREIGN KEY`, la categoría del café estaba repetida como texto en `productos` y las pantallas de `CoffeeCol_Mockup.pptx` no tenían rótulo de caso de uso. Diseñé el MER con **10 entidades** en notación Pata de Gallo resolviendo las relaciones N:M con entidades asociativas con atributos propios (`PEDIDO_ITEMS` y `USUARIO_FAVORITOS`) e identificando las entidades débiles (`USUARIO_DIRECCIONES` y `PUNTOS_HISTORIAL`), y rotulé las 4 pantallas del prototipo (`M-01 -> CU-01`, `M-02 -> CU-02`, `M-03 -> CU-03`, `M-04 -> CU-05`), mejorando los criterios **C4 y C5**. | Commit [`723a66c`](https://github.com/Juxnmp/ADSO-3413974/commit/723a66c) y commit Día 2 |

## 4. Qué construí nuevo

- **Dos (2) diagramas de actividades UML con calles (*swimlanes*), guardas entre corchetes y barras de bifurcación/unión concurrente (*Fork/Join*)** para `CU-03 Realizar checkout de pedido` y `CU-05 Canjear recompensa de fidelización` en [`01-diagramas-actividades.md`](./01-diagramas-actividades.md), [`01-actividad-checkout-cu03.svg`](./01-actividad-checkout-cu03.svg) y [`01-actividad-canje-puntos-cu05.svg`](./01-actividad-canje-puntos-cu05.svg).
- **Lista de chequeo diligenciada con 18 criterios verificables (5 de cobertura/trazabilidad)** y **Registro de 6 hallazgos corregidos con Antes/Después y segunda verificación** en [`06-lista-chequeo-y-registro-ajustes.md`](./06-lista-chequeo-y-registro-ajustes.md).
- **Informe técnico de análisis** en [`07-informe-analisis.md`](./07-informe-analisis.md).
- **Matriz de trazabilidad extremo a extremo (Anexo C)** cubriendo el 94,4 % de los 54 RF hasta clase de dominio, entidad del MER y pantalla del prototipo en [`08-matriz-trazabilidad.md`](./08-matriz-trazabilidad.md).

## 5. Artefactos entregados

**Producto 2**

- [x] Diagramas de actividades (2 o más): [`01-diagramas-actividades.md`](./01-diagramas-actividades.md), [`01-diagramas-actividades.drawio`](./01-diagramas-actividades.drawio), [`01-actividad-checkout-cu03.svg`](./01-actividad-checkout-cu03.svg) y [`01-actividad-canje-puntos-cu05.svg`](./01-actividad-canje-puntos-cu05.svg)
- [x] Plantillas extendidas de casos de uso (3 o más): [`02-plantillas-casos-uso-extendidas.md`](./02-plantillas-casos-uso-extendidas.md)
- [x] Modelo de dominio: [`03-modelo-dominio.md`](./03-modelo-dominio.md), [`03-modelo-dominio.drawio`](./03-modelo-dominio.drawio) y [`03-modelo-dominio.svg`](./03-modelo-dominio.svg)
- [x] Modelo entidad-relación: [`04-modelo-entidad-relacion.md`](./04-modelo-entidad-relacion.md), [`04-modelo-entidad-relacion.drawio`](./04-modelo-entidad-relacion.drawio) y [`04-modelo-entidad-relacion.svg`](./04-modelo-entidad-relacion.svg)
- [x] Prototipo inicial (3 o más pantallas): [`05-prototipo-mockups.md`](./05-prototipo-mockups.md) (4 pantallas rotuladas)
- [x] Lista de chequeo diligenciada (15 o más criterios): [`06-lista-chequeo-y-registro-ajustes.md`](./06-lista-chequeo-y-registro-ajustes.md) (18 criterios)
- [x] Registro de ajustes y segunda verificación: [`06-lista-chequeo-y-registro-ajustes.md`](./06-lista-chequeo-y-registro-ajustes.md) (6 hallazgos con Antes/Después)
- [x] Informe de análisis (Anexo E): [`07-informe-analisis.md`](./07-informe-analisis.md)
- [x] Matriz de trazabilidad (Anexo C): [`08-matriz-trazabilidad.md`](./08-matriz-trazabilidad.md)

## 6. Declaración de autoría

- [x] Declaro que el ajuste y lo construido nuevo en esta carpeta es **mi trabajo individual**.
- [x] Declaro que lo que tomé de mi equipo o de otra fuente está identificado en la sección 2.
- [x] Entiendo que el sábado 28 de noviembre de 2026 el instructor me hará **3 preguntas orales** sobre mis productos (una del producto 1, una del producto 2 y una tercera a su elección) y que, si respondo bien menos de 2, el producto sobre el que fallé queda con tope de 50.

Firma (usuario de GitHub y fecha): `@Juxnmp` · `2026-11-26`

## 7. Uso de inteligencia artificial

| Herramienta | Para qué la usé | Qué verifiqué o corregí yo |
|---|---|---|
| Asistente de IA en Antigravity IDE (Claude / Gemini) | Apoyo en la diagramación vectorial SVG/Draw.io de los diagramas de actividades, modelo de dominio y MER, y formateo de las tablas de los Anexos A, B, C y D. | Verifiqué que las plantillas extendidas no tuvieran detalles de implementación (SQL, PHP o nombres de tablas), que el modelo de dominio no tuviera métodos ni llaves foráneas, que todas las guardas de los diagramas de actividades coincidieran con los flujos alternos/excepciones de las plantillas y que las 10 entidades del MER reflejaran fielmente la base de datos de CoffeeCol. |

## 8. Autocontrol antes del push

- [x] Hice commits propios en al menos 2 días distintos entre la publicación de la guía (sábado 21 de noviembre de 2026) y la entrega.
- [x] No subí el marco documental del instructor, plantillas sin diligenciar ni archivos de otras personas.
- [x] Hice `push` y comprobé en GitHub que la carpeta está publicada.
