# README de entrega · Guía 2: Diseño de la solución · Producto 2

## 1. Datos de la entrega

| Campo | Valor |
|---|---|
| Producto | P2 (modelo de datos y verificación) |
| Usuario de GitHub del autor | `@Juxnmp` |
| Ficha | 3413974 |
| Caso elegido (nombre del proyecto) | **CoffeeCol / Tantico Café** — Plataforma web de comercio electrónico y fidelización para café de especialidad del Huila (`https://github.com/estiben08/cafe`) |
| Enlace al informe de análisis o SRS del caso (ruta en tu fork) | [`02-training-project/01-phase/01-analysis/02-requirements/04-evidence-learning/SRS_CoffeeCol_IEEE830_SENA_ADSO.docx`](../../../../01-analysis/02-requirements/04-evidence-learning/SRS_CoffeeCol_IEEE830_SENA_ADSO.docx) e Informe de Análisis [`02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md`](../../../../01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md) |
| Cuenta de GitHub con la que haces los commits | `@Juxnmp` |

## 2. Origen del insumo y trabajo en equipo

| Pregunta | Respuesta |
|---|---|
| ¿El SRS / informe de análisis lo elaboró un equipo? ¿Cuántas personas? | Sí, el SRS IEEE 830 y el repositorio base (`estiben08/cafe`, incluyendo el volcado inicial `api/coffeecol.sql` de 7 tablas) fueron elaborados por nuestro equipo de proyecto formativo de 3 aprendices (`@Juxnmp`, `@estiben08` y `@joanvargas130204`); el informe de análisis y el MER de la Guía 1 los estructuré en `G1-P2-coffeecol`. |
| ¿Qué parte del SRS es tuya? | La estructuración IEEE 830-1998, los requisitos no funcionales ISO/IEC 25010 (`RNF-001` a `RNF-022`), la caracterización de casos de uso y las matrices de trazabilidad. |
| ¿Los artefactos de esta entrega los hiciste tú solo? | **Sí.** Todos los artefactos de datos y verificación de esta carpeta (`B1` a `B7`: transformación a modelo lógico propio de 10 tablas en 3FN, normalización paso a paso 0FN→3FN, diccionario de datos completo de 61 columnas, scripts SQLite y MariaDB/InnoDB con `CHECK` y `ON DELETE`, políticas de seguridad RBAC y lista de chequeo de 24 criterios con verificador automático) son de **mi autoría individual**. |
| ¿Otro aprendiz usó o te compartió archivos de esta entrega? | Compartimos únicamente el SRS del equipo y el archivo base `api/coffeecol.sql` del repositorio `estiben08/cafe`, el cual audité, normalicé individualmente a mi esquema de 10 tablas en 3FN y ejecuté en SQLite 3 y en motor InnoDB (`mysql.exe` / MariaDB). |

## 3. Qué reutilicé, qué ajusté y qué hice nuevo

| Artefacto | Archivo en esta carpeta | Origen (ruta en mi fork o «nuevo») | Qué ajusté o agregué |
|---|---|---|---|
| **B1. Modelo conceptual ajustado** | [`01-B1-B2-modelo-conceptual-y-logico.md`](./01-B1-B2-modelo-conceptual-y-logico.md) (Sección 1) | `G1-P2-coffeecol/04-modelo-entidad-relacion.md` | Ajusté el MER de análisis a las especificaciones del motor relacional MariaDB 10.4 / MySQL InnoDB, estandarizando nombres en singular y `snake_case`. |
| **B2. Modelo lógico relacional y reglas** | [`01-B1-B2-modelo-conceptual-y-logico.md`](./01-B1-B2-modelo-conceptual-y-logico.md), [`.drawio`](./01-B1-B2-modelo-logico-relacional.drawio), [`.svg`](./01-B1-B2-modelo-logico-relacional.svg) y [`.png`](./01-B1-B2-modelo-logico-relacional.png) | Dump base `api/coffeecol.sql` del proyecto `estiben08/cafe` | Transformé las 7 tablas iniciales (que carecían de FK en `pedidos` y `pedido_items`) en **10 tablas relacionales en 3FN** con PK, 9 FK y el cuadro de 5 reglas de transformación. |
| **B3. Evidencia de normalización** | [`02-B3-normalizacion-paso-a-paso.md`](./02-B3-normalizacion-paso-a-paso.md) | **Nuevo** | Desarrollé paso a paso `0FN → 1FN → 2FN → 3FN` de 2 estructuras propias escribiendo todas las Dependencias Funcionales ($DF$): Caso 1 con llave compuesta `(id_pedido, id_producto)` y Caso 2 con dependencias transitivas (`recompensa` y `usuario`). |
| **B4. Diccionario de datos** | [`03-B4-diccionario-datos.md`](./03-B4-diccionario-datos.md) | **Nuevo** | Documenté el **100 % de las 10 tablas y sus 61 columnas** con estándar de nombrado, tipo, tamaño, restricciones y dominio de negocio. |
| **B5. Script SQL y evidencia de ejecución** | [`04-B5-script-sql-coffeecol.sql`](./04-B5-script-sql-coffeecol.sql), [`04-B5-script-mariadb-coffeecol.sql`](./04-B5-script-mariadb-coffeecol.sql), [`04-B5-evidencia-ejecucion.md`](./04-B5-evidencia-ejecucion.md), [`04-B5-evidencia-mariadb.txt`](./04-B5-evidencia-mariadb.txt) y [`04-B5-captura-mariadb.png`](./04-B5-captura-mariadb.png) | Refactorización profunda de `api/coffeecol.sql` (`estiben08/cafe`) | Reescribí el DDL completo para las 10 tablas con 9 `FOREIGN KEY` (`ON DELETE RESTRICT / CASCADE / SET NULL`), `UNIQUE`, `NOT NULL`, **16/17 restricciones `CHECK`** y lo ejecuté tanto en SQLite 3 como en motor InnoDB (`information_schema.TABLE_CONSTRAINTS`). |
| **B6. Políticas de seguridad y matriz de roles** | [`05-B6-politicas-seguridad-y-roles.md`](./05-B6-politicas-seguridad-y-roles.md) | `03-execute/14-week/02-optional-activity/CoffeeCol_Normativa.docx` (ampliado a seguridad de datos) | Definí **9 políticas técnicas** (3 Integridad, 3 Confidencialidad con hash y sal `bcrypt` + TLS 1.3 + Ley 1581, 3 Disponibilidad con backup diario y prueba mensual de restauración) y la matriz RBAC de **4 roles × 10 tablas**. |
| **B7. Lista de chequeo y hallazgos** | [`06-B7-lista-chequeo-y-hallazgos.md`](./06-B7-lista-chequeo-y-hallazgos.md) y [`verificar_consistencia_g2.py`](./verificar_consistencia_g2.py) | **Nuevo** | Construí y diligencié una lista de **24 criterios medibles** con severidad (`Crítico`, `Mayor`, `Menor`) aplicada a todos los artefactos de P1 y P2, junto con el registro de **5 hallazgos corregidos (`H-01` a `H-05`)** y verificador automático (`40/40 chequeos OK`). |

**Qué reutilicé (resumen en 3 a 5 líneas):**
Reutilicé el volcado SQL original `api/coffeecol.sql` (7 tablas y datos semilla de productos cafeteros) y la estructura de recompensas de `api/recompensas.php` del repositorio `estiben08/cafe`, además de los roles definidos en `CoffeeCol_Normativa.docx` (`03-execute/14-week`) y el Modelo Entidad-Relación elaborado en `G1-P2-coffeecol`.

**Qué ajusté para llevarlo al estándar de la rúbrica (resumen en 3 a 5 líneas):**
En `api/coffeecol.sql` original las tablas `pedidos` y `pedido_items` no tenían llaves foráneas declaradas, `productos.categoria` repetía cadenas de texto sin normalizar y el catálogo de recompensas estaba hardcodeado en PHP. Ajusté el esquema llevándolo a 10 tablas en 3FN, agregué las tablas `categoria_producto` y `recompensa`, declaré las 9 llaves foráneas con `ON DELETE` y añadí 16 restricciones `CHECK`.

**Qué hice completamente nuevo (resumen en 3 a 5 líneas):**
Hice completamente nuevos el cuadro formal de reglas de transformación conceptual→lógico (B2), la demostración matemática de normalización 0FN→1FN→2FN→3FN con dependencias funcionales de dos casos (B3), el diccionario de datos de las 10 tablas y 61 columnas (B4), la ejecución verificada del script SQL con pruebas de rechazo de `CHECK` y `FK` (B5), las 9 políticas de seguridad con matriz RBAC (B6) y la lista de chequeo de 24 criterios con 5 hallazgos corregidos (B7).

## 4. Autoverificación de mínimos

**Si es P2:**
- [x] B1 Modelo conceptual: ≥ 6 entidades, cardinalidades, ≥ 1 N:M y ≥ 1 1:N (10 entidades)
- [x] B2 Modelo lógico: ≥ 8 tablas con PK/FK y cuadro de reglas de transformación (10 tablas con PK y 9 FK)
- [x] B3 Normalización: ≥ 2 tablas de 0FN a 3FN con dependencias funcionales (una con llave compuesta y una con dependencia transitiva)
- [x] B4 Diccionario de datos completo (100 % de las 10 tablas y 61 columnas)
- [x] B5 Script SQL ejecutado sin errores (evidencia adjunta) y `ON DELETE` en ≥ 3 FK (9 FK con `ON DELETE` y 16 `CHECK`)
- [x] B6 ≥ 6 políticas de seguridad (con hash y sal en contraseñas y TLS) y matriz de ≥ 3 roles (9 políticas y 4 roles × 10 tablas)
- [x] B7 Lista de chequeo de ≥ 20 criterios, diligenciada sobre P1 y P2, con evidencia (24 criterios y 5 hallazgos corregidos)

## 5. Historial de commits

| Día | Qué avancé (mensaje del commit) |
|---|---|
| `2026-11-26 / 2026-11-27` (Día 1 · Commit [`3f408c9`](https://github.com/Juxnmp/ADSO-3413974/commit/3f408c9)) | `feat(G2-P2): modelo logico 3FN B1-B2, normalizacion B3, diccionario B4, script SQL ejecutado B5, seguridad B6 y checklist B7` |
| `2026-11-28` (Día 2) | Ejecución real del DDL en motor InnoDB (`04-B5-script-mariadb-coffeecol.sql`, `04-B5-evidencia-mariadb.txt`, `04-B5-captura-mariadb.png`), script verificador automático `verificar_consistencia_g2.py` (`40/40 OK`) y exportación `.png` |

## 6. Uso de inteligencia artificial (declaración obligatoria)

| Herramienta | Para qué la usé | Qué verifiqué o cambié después |
|---|---|---|
| Asistente de IA en Antigravity IDE (Claude / Gemini) | Apoyo en el formateo de las 61 filas del diccionario de datos Markdown, generación del diagrama vectorial `.svg` del modelo lógico y automatización de la prueba de ejecución del script SQL. | Verifiqué manualmente que los nombres y tipos de las 10 tablas coincidieran exactamente entre el diagrama B2, el diccionario B4 y el script SQL B5, comprobé que las dependencias funcionales de 2FN y 3FN estuvieran escritas formalmente y ejecuté las pruebas de fallo de `CHECK` y `ON DELETE RESTRICT`. |

## 7. Enlaces

- Informe de análisis / SRS del caso: [`../../../../01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md`](../../../../01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md)
- Carpeta del Producto 1 de diseño (`G2-P1-coffeecol`): [`../G2-P1-coffeecol/`](../G2-P1-coffeecol/)
- Carpeta de esta entrega en GitHub: `https://github.com/Juxnmp/ADSO-3413974/tree/main/02-training-project/01-phase/02-planning/06-architecture/04-evidence-learning/G2-P2-coffeecol`

## 8. Declaración de autoría

Declaro que los artefactos de esta carpeta son de mi autoría, que lo que reutilicé de mi trabajo del año o de otras fuentes está indicado en la sección 3, que no entregué como propio material del instructor ni de otros aprendices, y que puedo explicar cada artefacto en la verificación oral.

Usuario de GitHub: `@Juxnmp`  Fecha: `2026-11-26`
