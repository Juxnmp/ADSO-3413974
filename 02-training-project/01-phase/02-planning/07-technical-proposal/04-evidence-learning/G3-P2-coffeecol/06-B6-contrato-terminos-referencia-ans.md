# B6 · Lista de Verificación para Contrato, Matriz de Términos de Referencia (TDR) y Acuerdo de Nivel de Servicio (ANS)

**Competencia 220501094 · RAP 593061 · Criterio C7 (Peso 15)**  
**Proyecto:** CoffeeCol / Tantico Café · **Variante B** (120 usuarios, 30 concurrentes, 2 sedes, 99,5 % mensual, tope `$70.000.000 COP`)

---

## (a) Lista de Verificación de Información Necesaria para el Contrato (14 Elementos)

Supera el mínimo exigible de 10 elementos y vincula cada cláusula con la sección exacta de [`03-B3-propuesta-tecnica-v1.0.md`](./03-B3-propuesta-tecnica-v1.0.md) donde se cumple:

| # | Elemento Contractual Obligatorio | Estado | Sección de la Propuesta (`B3`) donde se cumple | Contenido Verificado |
|---|---|---|---|---|
| 1 | **Identificación de las partes** | ✅ Cumple | Portada y Sección 1 | Contratante (*Tantico Café*, 2 sedes Huila) y Contratista (Equipo técnico liderado por `@Juxnmp`). |
| 2 | **Objeto del contrato** | ✅ Cumple | Secciones 1 y 2 | Diseño, desarrollo, aprovisionamiento de infraestructura y puesta en producción de la plataforma web *CoffeeCol / Tantico Café*. |
| 3 | **Alcance (inclusiones, exclusiones y supuestos)** | ✅ Cumple | Sección 3 | Incluye 54 RF / 22 RNF, 2 equipos portátiles y VPS; excluye pasarela de pagos bancaria, app móvil nativa y licencias Siigo/Apple Developer. |
| 4 | **Valor total del contrato (v1.1)** | ✅ Cumple | Sección 8 (`B7`) y [`02-B2-presupuesto-coffeecol.xlsx`](./02-B2-presupuesto-coffeecol.xlsx) | **`$45.267.600 COP`** con IVA incluido para el Año 1 (`$38.040.000` antes de IVA + `$7.227.600` IVA 19 %; ajustado tras validación `B5`). |
| 5 | **Forma e hitos de pago (v1.1 · Ajuste `A-3`)** | ✅ Cumple | Sección 11 (`B7`) | **40 %** (`$18.107.040`) a la firma; **30 %** (`$13.580.280`) al aprobar catálogo, carrito, checkout y auth (Hito H2); **30 %** (`$13.580.280`) contra acta de paso a producción y capacitación (Hito H3). |
| 6 | **Plazos de ejecución y cronograma** | ✅ Cumple | Sección 6 (EDT y Ruta Crítica) | **47 días hábiles** (10 semanas) distribuidos en 10 tareas con holgura y ruta crítica verificada. |
| 7 | **Entregables verificables** | ✅ Cumple | Secciones 3, 5 y 12 | Código fuente en Git, BD MariaDB 11.4 LTS en 3FN (10 tablas), 2 portátiles configurados, VPS aprovisionado, manuales y actas QA. |
| 8 | **Criterios de aceptación** | ✅ Cumple | Secciones 5, 6 y `B6` (ANS) | Cumplimiento de las 4 fichas técnicas (`FT-SW-01..FT-HW-02`), pruebas sobre 54 RF sin defectos críticos y verificación de métricas de rendimiento. |
| 9 | **Garantías y soporte técnico (v1.1 · Ajuste `A-1`)** | ✅ Cumple | Sección 10 (`B7`) | **6 meses de garantía correctiva** sin costo adicional por defectos de programación + **10 h/mes** (`$400.000/mes`, ampliado de 8 a 10 h/mes tras `B5`) de soporte preventivo y parches durante el Año 1. |
| 10 | **Propiedad intelectual y titularidad** | ✅ Cumple | Sección 11 y `G3-P1/03-A4` | Cesión de derechos patrimoniales al contratante al cancelar el 100 % del contrato (Art. 183 Ley 23/1982); conservación de derechos morales (Art. 30). |
| 11 | **Confidencialidad y protección de datos personales** | ✅ Cumple | Sección 11 y `G3-P1/02-A3` | Cumplimiento estricto de Ley 1581 de 2012 y Decreto 1074 de 2015, cifrado TLS 1.3, contraseñas con `bcrypt` y secreto profesional sobre datos comerciales. |
| 12 | **Acuerdo de Nivel de Servicio (ANS / SLA)** | ✅ Cumple | Sección 10 y `B6` literal (c) | Disponibilidad **≥ 99,5 % mensual** (máx. 216 min/mes), respuesta ≤ 3,0 s, RPO ≤ 24 h, RTO ≤ 30 min y créditos de servicio por incumplimiento. |
| 13 | **Causales de terminación y gestión de cambios** | ✅ Cumple | Sección 11 | Terminación por mutuo acuerdo, incumplimiento grave con preaviso de 15 días hábiles y mecanismo formal de control de cambios sobre alcance/costo. |
| 14 | **Vigencia de la oferta** | ✅ Cumple | Sección 12 | **30 días calendario** a partir de la fecha de emisión (`2026-12-03` hasta `2027-01-02`), sujeta a variación de TRM superior al ±5 %. |

---

## (b) Matriz de Cumplimiento de Términos de Referencia — TDR (8 Requisitos Simulados por el Autor)

> *Nota metodológica:* Dado que la contraparte no entregó un pliego escrito previo, los siguientes 8 requisitos de Términos de Referencia (TDR) fueron estructurados a partir del SRS y de `Propuesta_Comercial_Tantik.docx` para validar objetivamente el cumplimiento de la oferta (superando el mínimo de 6 requisitos):

| # | Requisito de los Términos de Referencia (TDR) | Estado | Evidencia Técnica y Contractual en la Entrega |
|---|---|---|---|
| **TDR-01** | Publicar catálogo filtrable en 5 categorías de café con mapa interactivo de 37 municipios del Huila y carga ≤ 3,0 s. | **Cumple** | `RF-002`, `RF-006`, `RF-007`, `RNF-001` y Ficha `FT-SW-01` (`G3-P1`). |
| **TDR-02** | Garantizar integridad financiera del carrito y checkout mediante recálculo obligatorio en servidor y transacciones ACID. | **Cumple** | `RF-014`, `RF-020`, `RNF-006`, `RNF-015`, patrón *Facade* (`CheckoutFacade`) y BD InnoDB 3FN (`G2-P2`). |
| **TDR-03** | Soportar autenticación de clientes con Google/Magic Link y panel administrativo protegido con JWT HS256 y bloqueo por fuerza bruta. | **Cumple** | `RF-023` a `RF-029`, `RNF-004`, `RNF-005`, `RNF-010` y políticas `POL-CONF-01/02`. |
| **TDR-04** | Integrar programa de fidelización por puntos (niveles Espresso/Plata/Oro, bono anual cumpleaños y canje de recompensas). | **Cumple** | `RF-038` a `RF-042`, tablas `recompensa` y `puntos_historial` en `04-B5-script-mariadb-coffeecol.sql`. |
| **TDR-05** | Operar simultáneamente en las 2 sedes (Neiva y Pitalito) con 120 usuarios activos, 30 concurrentes y disponibilidad mensual ≥ 99,5 %. | **Cumple** | Variante B en `G3-P1/04-A5`, VPS Akamai/Linode 4 GB (SLA 99,99 %) y 2 portátiles Lenovo en `B1`/`B2`. |
| **TDR-06** | Contar con panel administrativo con KPIs, 4 gráficos estadísticos y exportación en CSV y PDF en menos de 5 segundos. | **Cumple** | `RF-051` a `RF-054`, `RNF-003` y dependencias `Chart.js v4` + `Dompdf` auditadas en `G3-P1/03-A4`. |
| **TDR-07** | Cumplir la normatividad colombiana de protección de datos (Ley 1581/2012) y licenciamiento comercial sin software sin licencia. | **Cumple** | 5 referentes verificados en `G3-P1/02-A3` y auditoría de 8 dependencias permisivas en `G3-P1/03-A4`. |
| **TDR-08** | Incorporar cobro en línea mediante pasarela bancaria (PSE/tarjetas) y facturación electrónica directa con Siigo en la v1.0. | **No cumple (Excluido)** | Declarado explícitamente como exclusión de la v1.0 en `B3` §3 y `A6` §4; arquitectura preparada (`CheckoutFacade`) para Fase 2. |

---

## (c) Acuerdo de Nivel de Servicio — ANS / SLA (4 Métricas Medibles)

Supera el mínimo de 3 métricas y está 100 % alineado con la Variante B (`99,5 %`) y con las fichas técnicas de `G3-P1`:

| # | Métrica de Servicio | Valor Comprometido | Ventana de Medición | Fuente / Instrumento de Medición | Compensación / Penalidad por Incumplimiento |
|---|---|---|---|---|---|
| **1** | **Disponibilidad mensual del servicio web y API** | **≥ 99,5 %** *(máximo 216 minutos = 3,6 horas de caída no programada al mes)* | Mensual calendario (`720 h`), excluyendo ventanas de mantenimiento pactadas con 48 h de aviso | Monitor sintético HTTP externo 24/7 con sonda cada 5 minutos sobre `https://tanticocafe.co/api/products.php` (incluido en `B2-07`) | Descuento (crédito de servicio) del **10 %** sobre la cuota mensual de soporte v1.1 (`$400.000/mes` por 10 h/mes) por cada bloque de `0,25 %` por debajo del `99,5 %` (tope 30 % mensual). |
| **2** | **Tiempo de respuesta del catálogo y API (`RNF-001`)** | **≤ 3,0 segundos** en percentil 95 (P95) con hasta 30 usuarios concurrentes | Mensual (medición continua y prueba de carga trimestral) | Logs de tiempo de respuesta de Apache/PHP + reporte mensual del monitor sintético externo | Diagnóstico y optimización obligatoria de índices/caché **sin costo adicional** en un plazo máximo de **5 días hábiles** tras la detección. |
| **3** | **Punto Objetivo de Recuperación (`RPO`) y Tiempo Objetivo de Recuperación (`RTO`)** | **`RPO ≤ 24 horas`** (máx. 1 día de pérdida en desastre mayor) y **`RTO ≤ 30 minutos`** para restaurar el servicio | Por incidente mayor + verificación en simulacro mensual de restauración | Bitácora automática de `mysqldump` diario + Linode Backups y acta mensual de prueba de restauración (`G2-P2/05-B6`) | Ejecución sin costo de jornada de recuperación de emergencia, auditoría de causa raíz en 48 h y **crédito del 15 %** en la cuota mensual de soporte si el `RTO` excede 60 minutos. |
| **4** | **Tiempo de primera respuesta a incidentes críticos (Severidad 1)** | **≤ 4 horas** (checkout caído o fallo de autenticación) · **≤ 24 horas** en incidentes medios (Severidad 2) | Por ticket reportado en horario operativo (`L–S 07:00–20:00`) | Sistema de tickets / canal oficial de soporte acordado entre las partes con sello de hora | Extensión gratuita de **2 horas adicionales de soporte** acumulables al mes siguiente por cada incumplimiento comprobado en Severidad 1. |
