# G3 · Propuesta técnica · README de entrega (Producto 2)

## 1. Identificación

| Campo | Valor |
|---|---|
| Producto | P2 Propuesta técnica y validación |
| Usuario de GitHub del autor | `@Juxnmp` |
| Ficha | 3413974 |
| Variante del escenario asignada (A, B, C o D) | **Variante B** (adoptada explícitamente como supuesto individual dado que el instructor no asignó variante por aprendiz y el compañero `@joanvargas130204` usó la Variante A): 120 usuarios totales, 30 concurrentes en pico, 2 sedes (Neiva y Pitalito), 99,5 % disponibilidad mensual, tope primer año `$70.000.000 COP` |
| Caso de estudio (nombre del proyecto de mi fork) | **CoffeeCol / Tantico Café** — Plataforma web de comercio electrónico y fidelización para café especial del Huila (`https://github.com/estiben08/cafe`) |
| Fecha de la última actualización | `2026-12-04` |
| Plazo de entrega | A más tardar el sábado 5 de diciembre de 2026 a las 6:00 a. m. |

## 2. Qué reutilicé de mi trabajo del año

| Artefacto de este producto | Archivo de origen en mi fork (ruta) | Cómo lo reutilicé |
|---|---|---|
| Diagrama de arquitectura y despliegue (`B3`) | `02-training-project/01-phase/02-planning/06-architecture/04-evidence-learning/G2-P1-coffeecol/05-A6-vista-despliegue.svg` y `03-A4-arquitectura-software.md` | Reutilicé la arquitectura de 3 capas y 4 nodos de G2-P1 y la redibujé/ajusté específicamente para la Variante B (2 sedes con portátiles Lenovo, VPS Akamai/Linode 4 GB en Miami, actualización a MariaDB 11.4 LTS y monitor sintético 24/7). |
| Alcance, requisitos y modelo de datos (`B3`, `B6`) | `02-training-project/01-phase/01-analysis/02-requirements/04-evidence-learning/SRS_CoffeeCol_IEEE830_SENA_ADSO.docx` y `G2-P2-coffeecol/04-B5-script-mariadb-coffeecol.sql` | Tomé los 54 RF, 22 RNF y las 10 tablas en 3FN para redactar las inclusiones/exclusiones de la propuesta, los criterios de aceptación y la matriz de cumplimiento TDR. |
| Condiciones comerciales base (`B3`, `B6`) | `Propuesta_Comercial_Tantik.docx` (`https://github.com/estiben08/cafe`) y `03-execute/14-week/02-optional-activity/CoffeeCol_Normativa.docx` | Reutilicé la referencia de pagos por hitos y las exclusiones de servicios de terceros (Siigo, Apple Developer), profesionalizándolas a un esquema formal de contrato y ANS medible. |
| Estimación base y especificaciones (`B2`, `B3`, `B7`) | `02-training-project/01-phase/02-planning/07-technical-proposal/04-evidence-learning/G3-P1-coffeecol/` (`A1`–`A6`) | Mantuve coherencia 100 % peso a peso entre las fichas técnicas, el dimensionamiento de licencias y los libros Excel `05-A6` y `02-B2` tanto en v1.0 como en v1.1. |

## 3. Qué ajusté o construí desde cero

| Artefacto | Qué cambié o construí | Por qué (necesidad del caso o criterio de la rúbrica) |
|---|---|---|
| **B1. Análisis comparativo de proveedores** (`01-B1-comparativo-proveedores.xlsx` y `.md`) | Construido desde cero: 2 categorías (`VPS Cloud` y `Portátiles 2 Sedes`) × 3 alternativas reales verificadas en mercado (`Akamai/Linode`, `DigitalOcean`, `AWS Lightsail`; `Lenovo IdeaPad Slim 3`, `HP 15`, `ASUS Vivobook S`), 5 criterios sumando `100 %` y TCO a 36 meses con fórmulas. | Cumplir nivel 100 del criterio **C1** (`Rubricas_G3.md`) evitando proveedores inventados o doble gravamen de IVA. |
| **B2. Presupuesto de SW y HW** (`02-B2-presupuesto-coffeecol.xlsx` y `.md`) | Construido desde cero: 6 categorías, SW y HW separados, directos/indirectos, únicos/recurrentes, columna de trazabilidad a nodos del diagrama, contingencia ligada por fórmula a 7 riesgos EMV (`8,10 %`), margen sobre precio 20 % (`Costo/(1-0,20)`), IVA 19 % al final y flujo a 36 meses. | Cumplir nivel 100 del criterio **C2** y Anexo D; actualizado a v1.1 (`$45.267.600 COP` con IVA Año 1, `64,67 %` del tope `$70 M`). |
| **B3. Propuesta técnica v1.0** (`03-B3-propuesta-tecnica-v1.0.pdf`, `.docx`, `.md` y diagrama `.png`/`.svg`) | Construido desde cero (10 páginas exactas, 12 secciones), diagrama de despliegue ajustado, EDT de 10 tareas con ES/EF/LS/LF, holgura y ruta crítica calculada (`47 días`) y matriz de 6 riesgos EMV. | Cumplir nivel 100 del criterio **C3** (`6 a 12 páginas`, 12 secciones y ruta crítica verificable). |
| **B4. Presentación de negociación** (`04-B4-presentacion-negociacion.pdf` y guion `.md`) | Construido desde cero: 10 diapositivas + guion de 10 min declarando objetivo, posición ideal, mínima y MAAN, orden centrado en el cliente y 4 objeciones anticipadas. | Cumplir nivel 100 del criterio **C4** para sustentar la sesión de validación `B5`. |
| **B5 y B7. Acta de validación y Propuesta v1.1** (`05-B5`, `07-B7` `.md`/`.docx`/`.pdf`) | Construidos desde cero tras la sesión real del `2026-12-02` con `@estiben08` (Cliente) y `@joanvargas130204` (Revisor Técnico): 5 sugerencias clasificadas (2 aceptadas, 1 negociada, 2 rechazadas con argumento técnico/normativo) y 2 ajustes técnicos (`A-1`: soporte 8→10 h/mes; `A-2`: 6→7 riesgos con `R7` TRM/VPS) + `A-3` (pagos 40/30/30) propagados a `v1.1`, `B2`, `B6` y `P1`. | Cumplir nivel 100 de los criterios **C5 y C6** con control de cambios completo. |
| **B6. Contrato, TDR y ANS** (`06-B6-contrato-terminos-referencia-ans.md`) | Construido desde cero: 14 elementos de contrato ligados a secciones de B3/B7, matriz TDR de 8 requisitos y ANS de 4 métricas medibles (actualizado con cuota v1.1 de `$400.000/mes`). | Cumplir nivel 100 del criterio **C7**. |

## 4. Enlaces a los entregables

### Solo Producto 2

- [x] B1. Análisis comparativo de proveedores (2 categorías, 3 alternativas reales c/u): [`01-B1-comparativo-proveedores.md`](./01-B1-comparativo-proveedores.md) y [`01-B1-comparativo-proveedores.xlsx`](./01-B1-comparativo-proveedores.xlsx)
- [x] B2. Presupuesto de software y hardware (fórmulas vivas, trazabilidad a nodos y margen): [`02-B2-presupuesto-coffeecol.md`](./02-B2-presupuesto-coffeecol.md) y [`02-B2-presupuesto-coffeecol.xlsx`](./02-B2-presupuesto-coffeecol.xlsx)
- [x] B3. Propuesta técnica versión 1.0 (12 secciones, 10 páginas, diagrama de despliegue ajustado): [`03-B3-propuesta-tecnica-v1.0.pdf`](./03-B3-propuesta-tecnica-v1.0.pdf), [`03-B3-propuesta-tecnica-v1.0.docx`](./03-B3-propuesta-tecnica-v1.0.docx), [`03-B3-propuesta-tecnica-v1.0.md`](./03-B3-propuesta-tecnica-v1.0.md) y [`03-B3-diagrama-despliegue-coffeecol.png`](./03-B3-diagrama-despliegue-coffeecol.png)
- [x] B4. Presentación a la contraparte (10 diapositivas + guion 10 min): [`04-B4-presentacion-negociacion.pdf`](./04-B4-presentacion-negociacion.pdf) y [`04-B4-presentacion-guion-10-min.md`](./04-B4-presentacion-guion-10-min.md)
- [x] B5. Acta de validación (5 sugerencias clasificadas, 2 ajustes técnicos + 1 comercial y confirmación escrita): [`05-B5-acta-validacion.md`](./05-B5-acta-validacion.md)
- [x] B6. Lista de verificación para contrato (14 ítems), matriz TDR (8 requisitos) y ANS (4 métricas): [`06-B6-contrato-terminos-referencia-ans.md`](./06-B6-contrato-terminos-referencia-ans.md)
- [x] B7. Propuesta ajustada versión 1.1 con control de cambios: [`07-B7-propuesta-v1.1-control-cambios.pdf`](./07-B7-propuesta-v1.1-control-cambios.pdf), [`07-B7-propuesta-v1.1-control-cambios.docx`](./07-B7-propuesta-v1.1-control-cambios.docx) y [`07-B7-propuesta-v1.1-control-cambios.md`](./07-B7-propuesta-v1.1-control-cambios.md)
- [x] Verificador automático de consistencia (`52/52 chequeos OK · 0 fallas`): [`verificar_consistencia_g3.py`](./verificar_consistencia_g3.py)

## 5. Autoevaluación de mínimos (marca solo lo que verificaste)

| Mínimo | Mi conteo |
|---|---|
| [P2] Alternativas por categoría / criterios que suman 100 % | `3 alternativas reales por categoría (2 categorías)` / `sí (30+25+20+15+10 = 100 %)` |
| [P2] Riesgos en la matriz (6 o más) / tareas de la EDT (10 o más, con duración y predecesoras) | `6 en v1.0 y 7 en v1.1` / `10 tareas con ES, EF, LS, LF, holgura y ruta crítica (47 días)` |
| [P2] Sugerencias clasificadas (4 o más) / ajustes de parámetros (2 o más) | `5 sugerencias (2 aceptadas, 1 negociada, 2 rechazadas)` / `2 ajustes técnicos + 1 comercial` |
| [P2] Fecha del acta de validación (anterior a la entrega) | `2026-12-02` |
| Mis hojas de cálculo usan fórmulas | `sí (SUM, SUMIF, ROUND, IF, referencias entre hojas en A6, B1 y B2)` |

## 6. Historial de trabajo

| Fecha | Qué hice ese día | Commits |
|---|---|---|
| `2026-11-27` | Estructura base de `G3-P2`, primer borrador de presupuesto B2, cronograma/EDT B3 y lista de contrato/ANS B6. | Commit [`0cf9db6`](https://github.com/Juxnmp/ADSO-3413974/commit/0cf9db6) |
| `2026-12-03` | Investigación de precios públicos reales para `B1` (Akamai/Linode, DigitalOcean, Lightsail; Lenovo, HP, ASUS) y reconstrucción de `B1.xlsx` y `B2.xlsx` con fórmulas vivas. | Commit [`e25d6cd`](https://github.com/Juxnmp/ADSO-3413974/commit/e25d6cd) |
| `2026-12-03` | Redacción y maquetación formal de `B3` v1.0 (10 págs. PDF/DOCX + diagrama de despliegue propio), 10 diapositivas `B4`, `B6` y verificador automático `verificar_consistencia_g3.py`. | Commit [`84aa377`](https://github.com/Juxnmp/ADSO-3413974/commit/84aa377) |
| `2026-12-04` | Registro del acta real de validación `B5` (`2026-12-02`), propagación de ajustes `A-1`, `A-2` y `A-3` en `B2`, `B6`, `P1-A6` y emisión de la Propuesta v1.1 `B7` (`.md`/`.docx`/`.pdf`) + `README.md` final. | Commits Día 3 en `G3-P2-coffeecol` |

## 7. Fuentes consultadas

| Fuente (nombre y enlace) | Fecha de consulta | Para qué la usé |
|---|---|---|
| Akamai Connected Cloud / Linode Pricing (`https://www.linode.com/pricing/`) | `2026-12-03` | Precio público de instancia Shared 4 GB (`$24 USD/mes`) y Linode Backups (`$5 USD/mes`) para `B1` y `B2`. |
| DigitalOcean Droplets Pricing (`https://www.digitalocean.com/pricing/droplets`) | `2026-12-03` | Precio público de Basic Droplet 4 GB (`$24 USD/mes`) y Daily Backups (+30 % = `$7,20 USD/mes`) para `B1`. |
| AWS Lightsail Pricing (`https://aws.amazon.com/lightsail/pricing/`) | `2026-12-03` | Precio público de bundle Linux 4 GB (`$24 USD/mes`) y snapshots automáticos para `B1`. |
| Alkosto Colombia — Portátiles (`https://www.alkosto.com/computadores-tablet/computadores-portatiles/c/BI_104_ALKOS`) | `2026-12-03` | Precio verificado de Lenovo IdeaPad Slim 3 16GB/512GB (`$2.368.070` IVA incl. → `$1.990.000` sin IVA) para `B1` y `B2`. |
| HP Store Colombia (`https://www.hp.com/co-es/shop/portatiles.html`) y ASUS Store Colombia (`https://www.asus.com/co/laptops/for-home/vivobook/`) | `2026-12-03` | Precios de referencia de HP 15-fc0272la (`$2.599.000` IVA incl.) y ASUS Vivobook S (`$3.299.000` IVA incl.) para `B1`. |
| MariaDB Foundation Maintenance Policy (`https://mariadb.org/about/#maintenance-policy`) | `2026-12-03` | Validación de fin de soporte de MariaDB 10.4 (jun 2024) y soporte activo de MariaDB 11.4 LTS hasta mayo 2029. |

## 8. Uso de herramientas de IA (declaración)

| Herramienta | Para qué la usé | Qué parte del producto | Cómo verifiqué el resultado |
|---|---|---|---|
| Asistente de IA en Antigravity IDE (Gemini) | Apoyo en la generación mediante Python (`openpyxl`, `python-docx`, `PyMuPDF`) de los libros Excel con fórmulas vivas, la diagramación SVG/PNG de despliegue, el formateo del PDF de 10 páginas y las 10 diapositivas. | Estructura de `01-B1.xlsx`, `02-B2.xlsx`, `03-B3` (PDF/DOCX/PNG), `04-B4.pdf` y `07-B7` (PDF/DOCX). | Consulté precios reales en fuentes públicas con fecha `2026-12-03`, realicé la validación real el `2026-12-02` con mis compañeros de equipo (`@estiben08` y `@joanvargas130204`), revisé visualmente el diagrama y las fórmulas Excel, y ejecuté el verificador automático `verificar_consistencia_g3.py` (`0 fallas`). |

## 9. Declaración de autoría

Declaro que este producto es de mi autoría, que lo elaboré reutilizando y ajustando el trabajo que realicé durante el año en mi fork, que las fuentes están citadas, que los usos de IA están declarados arriba y que puedo explicar cada decisión y cada cálculo en la verificación oral del sábado 5 de diciembre de 2026. Si trabajé con compañeros de equipo, lo indico aquí: el caso de estudio *CoffeeCol* (`estiben08/cafe`) y el SRS fueron trabajados en equipo con `@estiben08` y `@joanvargas130204`; en la sesión del `2026-12-02` ellos actuaron como contraparte de validación de mi propuesta (como consta en `05-B5-acta-validacion.md`), pero todos los cálculos, selección de proveedores, presupuesto y documentos de esta carpeta son mi trabajo individual bajo la **Variante B** (diferenciada de `@joanvargas130204`, quien trabajó la Variante A).

Declaro además que no incluí datos personales reales ni documentos reales de terceros en este repositorio público.

Usuario de GitHub: `@Juxnmp` · Fecha: `2026-12-04`
