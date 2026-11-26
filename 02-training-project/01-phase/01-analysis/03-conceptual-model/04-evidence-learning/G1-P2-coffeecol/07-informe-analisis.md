# Informe Técnico de Análisis Conceptual · CoffeeCol / Tantico Café

**Proyecto:** Plataforma Web de Comercio Electrónico y Fidelización *CoffeeCol / Tantico Café*  
**Ficha:** 3413974 · Tecnólogo en Análisis y Desarrollo de Software (ADSO)  
**Autor del análisis y ajustes:** `@Juxnmp`  
**Competencia:** 220501093 (RAP 592375, 592373 y 592374)

---

## 1. Síntesis de Requisitos Interpretados (Funcionales y No Funcionales)

A partir de la Especificación de Requisitos de Software (SRS bajo norma IEEE 830-1998) y de la auditoría técnica del código fuente del proyecto (`https://github.com/estiben08/cafe`), el alcance funcional y de calidad de **CoffeeCol / Tantico Café** se estructura en:

1. **Requisitos Funcionales (54 RF en 10 módulos de negocio):**
   - *Presentación y Trazabilidad de Origen (`RF-001` a `RF-005`):* Landing page, mapa interactivo vectorial SVG de los 37 municipios cafeteros del Huila y anuncios promocionales emergentes.
   - *Catálogo de Especialidad (`RF-006` a `RF-010`):* Exhibición y filtrado de 25 cafés especiales en 5 categorías (*tueste claro, tueste medio, tueste oscuro, cápsulas y origen especial*).
   - *Carrito de Compras y Checkout Transaccional (`RF-011` a `RF-022`):* Persistencia local del carrito, limpieza de ítems huérfanos, cálculo automático de tarifa de envío ($12.000 COP o gratuito en compras superiores a $150.000 COP), registro atómico de órdenes (`TAN-YYYYMMDD-NNNN`) y ciclo de estados (`pendiente → procesando → enviado → entregado` o `cancelado`).
   - *Autenticación Dual (`RF-023` a `RF-029`):* Ingreso de clientes mediante Google Sign-In y *Magic Link* (Firebase Auth) con sincronización en base de datos, e ingreso independiente de administradores con `bcrypt`, token JWT HS256 (1 h) y bloqueo tras 5 intentos fallidos en 15 minutos.
   - *Perfil, Direcciones, Favoritos y Fidelización por Puntos (`RF-030` a `RF-042`):* Libreta de direcciones, lista de favoritos, acumulación de 1 punto por cada $1.000 COP, clasificación en niveles *Espresso* (<500), *Plata* (500–999) y *Oro* (≥1000), bono anual de cumpleaños (+100 puntos) y canje de 3 niveles de recompensas (300, 500 y 1000 puntos).
   - *Contacto Comercial y Panel Administrativo con KPIs (`RF-043` a `RF-054`):* Captación de caficultores, CRUD de productos/anuncios, gestión de pedidos/clientes y tablero analítico con 4 gráficos estadísticos y exportación a CSV/PDF.
2. **Requisitos No Funcionales (22 RNF clasificados según ISO/IEC 25010):**
   - *Rendimiento:* Carga del catálogo ≤ 3 s (`RNF-001`), respuesta del carrito < 500 ms (`RNF-002`) y reportes < 5 s (`RNF-003`).
   - *Seguridad y Confiabilidad:* Verificación obligatoria de firma JWT (`RNF-004`), hash `bcrypt` (`RNF-005`), **recálculo de totales en el servidor** (`RNF-006`), secretos en `.env` (`RNF-009`), degradación controlada ante caída de Firebase (`RNF-014`) y **atomicidad transaccional ACID** en pedidos y puntos (`RNF-015`).
   - *Usabilidad, Mantenibilidad y Normativa:* Diseño responsivo 360 px–1920 px (`RNF-011`), validación en español (`RNF-013`), unificación de acceso a datos en PDO (`RNF-016`) y cumplimiento de las Leyes 1581 de 2012 y 527 de 1999 (`RNF-021`, `RNF-022`).

---

## 2. Índice y Enlaces a los Modelos de Análisis Elaborados

| Modelo / Artefacto | Ubicación en el repositorio | Resumen técnico del modelo |
|---|---|---|
| **Caracterización y Metodología** | [`../G1-P1-coffeecol/01-caracterizacion-y-metodologia.md`](../G1-P1-coffeecol/01-caracterizacion-y-metodologia.md) | Caracterización en 4 dimensiones, comparación Scrum vs. XP vs. RUP vs. RAD y selección justificada de **Scrum + Kanban**. |
| **Plan de Actividades de Análisis** | [`../G1-P1-coffeecol/02-plan-actividades-analisis.md`](../G1-P1-coffeecol/02-plan-actividades-analisis.md) | Cronograma de 8 actividades priorizadas (MoSCoW) con responsable, fechas, entregables y diagrama de Gantt. |
| **Matriz Requisito → Caso de Uso** | [`../G1-P1-coffeecol/03-matriz-requisito-caso-uso.md`](../G1-P1-coffeecol/03-matriz-requisito-caso-uso.md) | Cobertura del **94,4 % (51/54 RF)** en 12 casos de uso principales + 3 subcasos (`<<include>>`/`<<extend>>`), justificando los 3 RF visuales. |
| **Diagrama de Casos de Uso UML** | [`../G1-P1-coffeecol/04-diagrama-casos-uso.svg`](../G1-P1-coffeecol/04-diagrama-casos-uso.svg) ([`.drawio`](../G1-P1-coffeecol/04-diagrama-casos-uso.drawio)) | 15 casos de uso dentro de la frontera, 3 actores primarios, 1 actor secundario (`Firebase Auth`), generalización, 3 `<<include>>` y 2 `<<extend>>`. |
| **Diagramas de Actividades UML** | [`./01-diagramas-actividades.md`](./01-diagramas-actividades.md) ([`CU-03.svg`](./01-actividad-checkout-cu03.svg), [`CU-05.svg`](./01-actividad-canje-puntos-cu05.svg)) | 2 flujos críticos con calles por actor, guardas entre corchetes y barras de bifurcación/unión concurrente (*Fork/Join*). |
| **Plantillas Extendidas de CU** | [`./02-plantillas-casos-uso-extendidas.md`](./02-plantillas-casos-uso-extendidas.md) | 3 plantillas (`CU-01`, `CU-03`, `CU-05`) bajo Anexo A, sin detalles tecnológicos y sincronizadas 1 a 1 con los diagramas de actividades. |
| **Modelo de Dominio Conceptual** | [`./03-modelo-dominio.md`](./03-modelo-dominio.md) ([`.svg`](./03-modelo-dominio.svg), [`.drawio`](./03-modelo-dominio.drawio)) | 11 clases conceptuales con ≥ 3 atributos de negocio, sin métodos ni FK, con generalización (`Usuario`) y clase de asociación (`DetallePedido`). |
| **Modelo Entidad-Relación (MER)** | [`./04-modelo-entidad-relacion.md`](./04-modelo-entidad-relacion.md) ([`.svg`](./04-modelo-entidad-relacion.svg), [`.drawio`](./04-modelo-entidad-relacion.drawio)) | 10 entidades en notación Pata de Gallo con entidades asociativas (`PEDIDO_ITEMS`, `USUARIO_FAVORITOS`) y entidades débiles (`USUARIO_DIRECCIONES`, `PUNTOS_HISTORIAL`). |
| **Prototipo Inicial (Mockups)** | [`./05-prototipo-mockups.md`](./05-prototipo-mockups.md) | 4 pantallas rotuladas con el código de su caso de uso (`M-01 -> CU-01`, `M-02 -> CU-02`, `M-03 -> CU-03`, `M-04 -> CU-05`). |
| **Matriz de Trazabilidad Completa** | [`./08-matriz-trazabilidad.md`](./08-matriz-trazabilidad.md) | Trazabilidad extremo a extremo (Anexo C) desde cada RF hasta Caso de Uso, Actividad, Plantilla, Clase de Dominio, Entidad MER y Pantalla. |

---

## 3. Resultado de la Verificación y Resumen de Ajustes Realizados

Se aplicó la lista de chequeo de **18 criterios verificables** ([`06-lista-chequeo-y-registro-ajustes.md`](./06-lista-chequeo-y-registro-ajustes.md)):
- **En la 1.ª revisión (sobre los artefactos base del año y el repositorio `estiben08/cafe`):** Cumplieron **12 de 18 criterios (66,7 %)** y se detectaron **6 hallazgos de incumplimiento (`H-01` a `H-06`)**: ausencia de relaciones `<<extend>>` con puntos de extensión (`H-01`), presencia de nombres de archivos PHP y tablas SQL dentro de flujos narrativos de casos de uso (`H-02`), mezcla de llaves foráneas y métodos en el diagrama conceptual (`H-03`), ausencia de la clase/entidad `Recompensa` por estar hardcodeada en un arreglo PHP (`H-04`), falta de llaves foráneas formales en `pedido_items` y categoría repetida como texto en `productos` (`H-05`), y pantallas de mockup sin rótulo de caso de uso (`H-06`).
- **En la 2.ª revisión (tras ejecutar los 6 ajustes documentados en el Anexo D):** Cumplen **18 de 18 criterios (100 % de conformidad)**, dejando el modelo conceptual consistente, verificado y listo como insumo directo para la fase de diseño arquitectónico y modelo lógico normalizado en 3FN (Guía 2).
