# G3 · Propuesta técnica · README de entrega (Producto 1)

## 1. Identificación

| Campo | Valor |
|---|---|
| Producto | P1 Especificaciones técnicas |
| Usuario de GitHub del autor | `@Juxnmp` |
| Ficha | 3413974 |
| Variante del escenario asignada (A, B, C o D) | **Variante B** (supuesto individual declarado — el instructor no asignó variante por aprendiz y el compañero `@joanvargas130204` eligió la Variante A): 120 usuarios totales, 30 concurrentes en pico, 2 sedes, 99,5 % disponibilidad mensual, tope primer año $70.000.000 COP |
| Caso de estudio (nombre del proyecto de mi fork) | **CoffeeCol / Tantico Café** — Plataforma web de comercio electrónico y fidelización para café especial del Huila (`https://github.com/estiben08/cafe`) |
| Fecha de la última actualización | `2026-12-04` |
| Plazo de entrega | A más tardar el sábado 5 de diciembre de 2026 a las 6:00 a. m. |

## 2. Qué reutilicé de mi trabajo del año

| Artefacto de este producto | Archivo de origen en mi fork (ruta) | Cómo lo reutilicé |
|---|---|---|
| Fichas técnicas (`A1` y `A2`) | `03-execute/14-week/02-optional-activity/CoffeeCol_Normativa.docx` e Informe de Análisis/Diseño (`G1-P2-coffeecol` y `G2-P1-coffeecol`) | Tomé el stack real del proyecto (Apache, PHP 8.5, MariaDB 10.4, Bootstrap 5.3, Chart.js v4) y las métricas de rendimiento/seguridad del SRS (`RNF-001` a `RNF-015`) para construir el formato propio de 14 campos y las 4 fichas técnicas con 6 a 7 características medibles cada una. |
| Referente técnico (`A3`) | `03-execute/14-week/02-optional-activity/CoffeeCol_Normativa.docx` y sección 1.8 del SRS | Separé las reglas internas de `CoffeeCol_Normativa.docx` de la normatividad legal vigente y construí la matriz con Ley 1581/2012 (Decreto 1074/2015), Ley 23/1982, Decisión Andina 351/1993, ISO/IEC 25010:2011 y Ley 527/1999 + Ley 1273/2009 verificadas en fuente oficial. |
| Dimensionamiento de licencias (`A4`) | `composer.json` del repositorio del proyecto `https://github.com/estiben08/cafe` | Inventarié las dependencias reales del código (`firebase/php-jwt`, `vlucas/phpdotenv`, `kreait/firebase-php`, `lcobucci/jwt`, `lcobucci/clock`, `Bootstrap 5.3`, `Chart.js v4`, `Dompdf`) con su licencia SPDX y calculé las cantidades de los 7 componentes con fórmulas de la Variante B. |
| Estimación económica (`A6`) | Modelo de costos preliminar del SRS (7 módulos) y `Propuesta_Comercial_Tantik.docx` (`estiben08/cafe`) | Amplié el modelo de 7 a **10 ítems de esfuerzo por el método PERT de tres puntos** y proyecté los costos directos/indirectos y únicos/recurrentes a 12 y 36 meses con fórmulas vivas en `.xlsx`. |

## 3. Qué ajusté o construí desde cero

| Artefacto | Qué cambié o construí | Por qué (necesidad del caso o criterio de la rúbrica) |
|---|---|---|
| **A1 y A2. Formato de 14 campos y 4 Fichas Técnicas** (`01-A1-A2-formato-y-fichas-tecnicas.md`) | Construí un formato propio de 14 campos basado en ISO/IEC/IEEE 29148 e ISO/IEC 25010 y diligencié 4 fichas (2 de software: `FT-SW-01` aplicación propia CoffeeCol y `FT-SW-02` pila servidor Apache/PHP/MariaDB; y 2 de hardware/infraestructura: `FT-HW-01` VPS Cloud y `FT-HW-02` 2 portátiles para las 2 sedes) con 6 a 7 características medibles sin exigir marcas. | Cumplir al 100 % los criterios **C1 y C2** de `Rubricas_G3.md` derivando cantidades y capacidades de la Variante B. |
| **A3. Referente técnico legal vs. normativa interna** (`02-A3-referente-tecnico-normativo.md`) | En `CoffeeCol_Normativa.docx` solo había reglas operativas internas; construí la tabla con los 4 referentes obligatorios más el 5.º referente de comercio electrónico/delitos informáticos con enlaces oficiales verificados el `2026-11-26` y separé explícitamente la normativa interna. | Cumplir el nivel 100 del criterio **C3** evitando confundir reglas del proyecto con normatividad legal. |
| **A4, A5 y A6. Licencias, Capacidad Técnica y Modelo Excel 12/36 meses** (`03-A4`, `04-A5`, `05-A6.xlsx`) | Dimensioné 7 componentes de licencias con fórmula, auditando 8 dependencias reales de `composer.json`; calculé 7 parámetros de capacidad ($RPS$, RAM, almacenamiento a 36 meses, ancho de banda, SLA, RPO/RTO y puestos por sede) y construí el libro `.xlsx` con fórmulas vivas a 12 y 36 meses. | Cumplir el nivel 100 de los criterios **C4, C5 y C6** de `Rubricas_G3.md`. |

## 4. Enlaces a los entregables

### Solo Producto 1

- [x] A1. Formato de ficha técnica (14 campos): [`01-A1-A2-formato-y-fichas-tecnicas.md`](./01-A1-A2-formato-y-fichas-tecnicas.md)
- [x] A2. Fichas técnicas diligenciadas (4 fichas con 6–7 características medibles): [`01-A1-A2-formato-y-fichas-tecnicas.md`](./01-A1-A2-formato-y-fichas-tecnicas.md)
- [x] A3. Referente técnico (5 referentes verificados con fecha y enlace oficial): [`02-A3-referente-tecnico-normativo.md`](./02-A3-referente-tecnico-normativo.md)
- [x] A4. Dimensionamiento de licencias e inventario de dependencias: [`03-A4-dimensionamiento-licencias.md`](./03-A4-dimensionamiento-licencias.md)
- [x] A5. Estimación de condiciones técnicas (7 parámetros con fórmula): [`04-A5-estimacion-condiciones-tecnicas.md`](./04-A5-estimacion-condiciones-tecnicas.md)
- [x] A6. Estimación preliminar de condiciones económicas (hoja de cálculo `.xlsx` con fórmulas vivas + documento): [`05-A6-estimacion-economica-coffeecol.xlsx`](./05-A6-estimacion-economica-coffeecol.xlsx) y [`05-A6-estimacion-economica-preliminar.md`](./05-A6-estimacion-economica-preliminar.md)

## 5. Autoevaluación de mínimos (marca solo lo que verificaste)

| Mínimo | Mi conteo |
|---|---|
| [P1] Fichas diligenciadas / características medibles por ficha | `4 fichas` / `6 a 7 características medibles por ficha` |
| [P1] Referentes técnicos (4 o más) / incluyen Ley 1581 de 2012, Ley 23 de 1982, Decisión Andina 351 y un estándar | `5 referentes` / `sí` |
| [P1] Componentes de licencias / dependencias inventariadas | `7 componentes` / `8 dependencias de código` |
| Mis hojas de cálculo usan fórmulas | `sí` (`SUM`, `ROUND`, `IF`, referencias entre hojas) |

## 6. Historial de trabajo

| Fecha | Qué hice ese día | Commits |
|---|---|---|
| `2026-11-26` | Construcción del formato A1 (14 campos), las 4 fichas técnicas A2, los 5 referentes normativos A3, el dimensionamiento de licencias A4, los 7 parámetros técnicos A5 y el borrador inicial del libro Excel A6. | Commit [`f1a7653`](https://github.com/Juxnmp/ADSO-3413974/commit/f1a7653) |
| `2026-12-03` | Actualización de `FT-SW-02` y `A4` a **MariaDB 11.4 LTS** (soporte activo hasta 2029 frente a 10.4 EOL), verificación oficial de enlaces normativos en `A3` y adición del costo de reemplazo de librerías (Anexo D). | Commit [`280416f`](https://github.com/Juxnmp/ADSO-3413974/commit/280416f) |
| `2026-12-03` | Sincronización peso a peso de `05-A6-estimacion-economica-coffeecol.xlsx` y `.md` con los precios reales verificados de Akamai/Linode y Alkosto (`B1` y `B2`), validando fórmulas vivas y cumplimiento del tope Variante B. | Commit [`e134491`](https://github.com/Juxnmp/ADSO-3413974/commit/e134491) |
| `2026-12-04` | Propagación a `FT-SW-01` y `05-A6` (v1.1) de los ajustes reales acordados en el acta de validación `B5` (`A-1` soporte de 8 a 10 h/mes y `A-2` contingencia de 7 riesgos = `$2.280.000`). | Commit Día 3 en `G3-P1-coffeecol` |

## 7. Fuentes consultadas

| Fuente (nombre y enlace) | Fecha de consulta | Para qué la usé |
|---|---|---|
| SUIN-Juriscol — Ley Estatutaria 1581 de 2012 (`https://www.suin-juriscol.gov.co/viewDocument.asp?ruta=Leyes/1683816`) | `2026-12-03` | Verificación de artículos 4, 9, 12 y 17 sobre autorización y seguridad de datos personales en `A3`. |
| Función Pública — Ley 23 de 1982 (`https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=3431`) y Decreto 1360 de 1989 | `2026-12-03` | Verificación de derechos morales (Art. 30) y cesión patrimonial de software (Art. 182–183) en `A3` y `A4`. |
| Dirección Nacional de Derecho de Autor — Decisión Andina 351 de 1993 (`http://derechodeautor.gov.co:8080/documents/10181/182597/DECISION+351+DE+1993.pdf`) | `2026-12-03` | Verificación del Capítulo VIII (Programas de ordenador, Art. 23–27) en `A3` y `A4`. |
| ISO — ISO/IEC 25010:2011 (`https://www.iso.org/standard/35733.html`) | `2026-12-03` | Modelo de calidad para las características medibles de las fichas técnicas `A2` y referentes `A3`. |
| Secretaría del Senado — Ley 527 de 1999 (`http://www.secretariasenado.gov.co/senado/basedoc/ley_0527_1999.html`) y Ley 1273 de 2009 | `2026-12-03` | Validez probatoria de mensajes de datos y protección contra delitos informáticos en `A3`. |
| MariaDB Foundation — Maintenance Policy (`https://mariadb.org/about/#maintenance-policy`) | `2026-12-03` | Verificación de fin de soporte (EOL) de MariaDB 10.4 y soporte activo hasta mayo 2029 de MariaDB 11.4 LTS en `A2` y `A4`. |
| Akamai Connected Cloud / Linode Pricing (`https://www.linode.com/pricing/`) y Alkosto Portátiles (`https://www.alkosto.com/computadores-tablet/computadores-portatiles/c/BI_104_ALKOS`) | `2026-12-03` | Precios públicos verificados de VPS 4 GB + Backups y portátiles 16 GB/512 GB para `A4` y `A6`. |

## 8. Uso de herramientas de IA (declaración)

| Herramienta | Para qué la usé | Qué parte del producto | Cómo verifiqué el resultado |
|---|---|---|---|
| Asistente de IA en Antigravity IDE (Gemini) | Apoyo en el estructurado de las tablas Markdown de `A1`–`A5` y generación mediante script Python (`openpyxl`) del libro `.xlsx` con fórmulas vivas. | Formato de tablas en `01` a `05` y estructura de hojas de `05-A6-estimacion-economica-coffeecol.xlsx`. | Verifiqué cada cita legal en las páginas oficiales del Estado colombiano (SUIN-Juriscol, Función Pública, Senado, DNDA), comprobé el ciclo de vida de MariaDB 11.4 LTS, audité las licencias reales en `composer.json` de `estiben08/cafe`, consulté precios públicos vigentes y validé que todas las celdas de totales en Excel tuvieran fórmulas vivas. |

## 9. Declaración de autoría

Declaro que este producto es de mi autoría, que lo elaboré reutilizando y ajustando el trabajo que realicé durante el año en mi fork, que las fuentes están citadas, que los usos de IA están declarados arriba y que puedo explicar cada decisión y cada cálculo en la verificación oral del sábado 5 de diciembre de 2026. Si trabajé con compañeros de equipo, lo indico aquí: el proyecto base CoffeeCol (`estiben08/cafe`) y el SRS fueron trabajados en equipo con `@estiben08` y `@joanvargas130204`, pero este Producto 1 es 100 % individual y diferenciado bajo la **Variante B** (`@joanvargas130204` usó la Variante A).

Declaro además que no incluí datos personales reales ni documentos reales de terceros en este repositorio público.

Usuario de GitHub: `@Juxnmp` · Fecha: `2026-12-03`
