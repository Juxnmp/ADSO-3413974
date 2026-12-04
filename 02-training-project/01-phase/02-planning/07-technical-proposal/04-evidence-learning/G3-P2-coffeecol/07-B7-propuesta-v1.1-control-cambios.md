# B7 · Propuesta Técnica Ajustada (Versión 1.1) y Control de Cambios · CoffeeCol / Tantico Café

**Código de Documento:** `PT-COFFEECOL-G3-V1.1`  
**Competencia:** 220501094 · RAP 593062 y 593061 · Criterios C3 y C6  
**Autor (GitHub):** `@Juxnmp` · **Ficha:** 3413974 (ADSO — SENA CIES Neiva)  
**Variante Aplicada (Anexo A):** **Variante B** (`120` usuarios totales · `30` concurrentes · `2` sedes: Neiva y Pitalito · `99,5 %` mensual · Tope `$70.000.000 COP`)  
**Fecha de Emisión v1.1:** `2026-12-04` · **Vigencia de la Oferta:** `30 días calendario` (hasta `2027-01-03`) · **Versión:** `1.1 (Aprobada tras validación B5)`

---

## Control de Cambios (Trazabilidad `v1.0 → v1.1`)

| Versión | Fecha | Responsable | Resumen de Cambios Aplicados | Origen | Impacto Cuantificado |
|---|---|---|---|---|---|
| **1.0** | `2026-12-03` | `@Juxnmp` | Emisión inicial de la Propuesta Técnica y Económica (`03-B3`), con 12 secciones, diagrama de despliegue ajustado, EDT de 10 tareas (47 días), 6 riesgos (`EMV = $2.040.000`), soporte 8 h/mes, pagos 50/25/25 y oferta Año 1 de `$43.482.600 COP` IVA incluido. | Elaboración inicial G3 | Línea base (`62,12 %` del tope `$70 M`). |
| **1.1** | `2026-12-04` | `@Juxnmp` | 1) **Ajuste `A-1`:** Ampliación de bolsa de soporte preventivo/correctivo de **`8 h/mes` (`$320.000`) a `10 h/mes` (`$400.000`)** para las 2 sedes (`FT-SW-01`, `A6`, `B2-09`, `B6`).<br>2) **Ajuste `A-2`:** Incorporación del **7.º riesgo `R7`** (variación TRM > 5 % / tarifa VPS Cloud a 36 meses, `20 % × $1.200.000 = $240.000`), elevando la contingencia de `$2.040.000` (`7,50 %`) a **`$2.280.000`** (`8,10 %`).<br>3) **Ajuste comercial `A-3`:** Redistribución de hitos de pago de **`50/25/25` a `40/30/30`** (`$18.107.040` / `$13.580.280` / `$13.580.280`).<br>4) Registro de **2 sugerencias rechazadas** con sustento técnico/normativo (`S-04` clúster activo-activo y `S-05` pasarela PSE sin costo adicional). | Acta de Validación [`05-B5-acta-validacion.md`](./05-B5-acta-validacion.md) (sesión del `2026-12-02` con `@estiben08` y `@joanvargas130204`) | **Costo base:** `+$1.200.000` (`$29,23 M → $30,43 M`).<br>**Precio Venta con IVA Año 1:** **`+$1.785.000`** (`$43.482.600 → $45.267.600 COP`, **`64,67 %`** del tope `$70 M`, holgura `$24.732.400`).<br>**Plazo:** `0 días` (se mantiene en 47 días hábiles). |

---

## 1. Resumen Ejecutivo (Actualizado v1.1)

Esta versión **1.1** consolida la propuesta técnica y económica definitiva para diseñar, construir, aprovisionar, desplegar y operar la plataforma **CoffeeCol / Tantico Café** bajo la **Variante B** (`120` usuarios activos, `30` concurrentes en hora pico, `2` sedes físicas en Neiva y Pitalito, disponibilidad mensual `≥ 99,5 %` y tope presupuestal de primer año de `$70.000.000 COP`), incorporando los acuerdos validados con la contraparte (`@estiben08` como Cliente y `@joanvargas130204` como Revisor Técnico) en la reunión del `2026-12-02`.

Tras ampliar el soporte mensual de 8 a **10 horas/mes** (`A-1`), incorporar la cobertura cambiaria **R7** en la reserva de contingencia (`A-2`) y flexibilizar los hitos de pago al **40 % / 30 % / 30 %** (`A-3`), la oferta comercial definitiva del **Año 1** queda en **`$45.267.600 COP` IVA incluido** (`$38.040.000` antes de IVA + `$7.227.600` IVA 19 %), lo cual equivale al **`64,67 %`** del tope presupuestal y conserva una holgura de **`$24.732.400 COP`**. El plazo de ejecución se mantiene inalterado en **47 días hábiles**.

---

## 2. Entendimiento de la Necesidad, Alcance y Solución Técnica (Secciones 2 a 5 Consolidadas)

- **Necesidad y Alcance (`B3` §§2–3):** Se ratifica la cobertura del 100 % de los **54 Requisitos Funcionales y 22 Requisitos No Funcionales** del SRS de CoffeeCol (vitrina y mapa SVG de 37 municipios del Huila, catálogo en 5 categorías, carrito persistente, checkout transaccional con recálculo en servidor, autenticación Firebase Auth + JWT HS256, perfil/direcciones/favoritos, club de fidelización por puntos y panel administrativo con 4 gráficos `Chart.js v4` y exportación CSV/PDF). Se mantienen explícitamente excluidas de la v1.1 la pasarela bancaria PSE/Wompi (`S-05` rechazada; `CheckoutFacade` preparado para Fase 2), la facturación electrónica Siigo y las apps móviles nativas.
- **Arquitectura y Despliegue (`B3` §4):** Se mantiene la arquitectura de **3 capas estrictas en 4 nodos** (`03-B3-diagrama-despliegue-coffeecol.png`): 2 portátiles **Lenovo IdeaPad Slim 3** (16 GB/512 GB, Neiva y Pitalito) → VPS Cloud **Akamai/Linode 4 GB + Backups** en Miami (Ubuntu 24.04 LTS, Apache 2.4, PHP 8.5, **MariaDB 11.4 LTS** con soporte hasta 2029 en `127.0.0.1:3306`) → **Google Firebase Auth** (< 50k MAU gratis) + Monitor sintético externo 24/7. La solicitud de un segundo VPS en clúster activo-activo (`S-04`) fue rechazada por costo desproporcionado para 30 concurrentes.
- **Especificaciones Técnicas (`G3-P1`):** Ficha `FT-SW-01` actualizada a versión `1.1` reflejando el soporte mensual de **10 h/mes**, junto con `FT-SW-02`, `FT-HW-01`, `FT-HW-02`, los 5 referentes legales verificados (`A3`), las 8 dependencias permisivas auditadas (`A4`) y los 7 parámetros de capacidad (`A5`).

---

## 3. Cronograma, Ruta Crítica y Equipo (Secciones 6 y 7 — Sin Variación de Plazo)

Los ajustes acordados en `B5` son de naturaleza operativa, financiera y de gestión de riesgos, por lo que **no alteran las 10 tareas de la EDT ni la duración total de `47 días hábiles`** (ruta crítica intacta: **`T1 → T2 → T3 → T5 → T7 → T8 → T9 → T10`**; holguras de `20 días` en `T4` y `1 día` en `T6`). El equipo permanece integrado por los 3 roles ADSO liderados técnicamente por `@Juxnmp`.

---

## 4. Presupuesto Definitivo v1.1 Propagado (Sección 8 — Coherente con `02-B2.xlsx` y `G3-P1/05-A6.xlsx`)

| Concepto Financiero (Variante B · COP · TRM $4.000) | Versión 1.0 (Año 1) | Versión 1.1 (Año 1) | Variación (`v1.1 - v1.0`) | Versión 1.1 (36 Meses) |
|---|---:|---:|---:|---:|
| 1. Talento Humano de Desarrollo (368 h PERT · Software, Directo, Único) | `$15.480.000` | `$15.480.000` | `$0` | `$15.480.000` |
| 2. Licencias Software Base (`$0`) + Dominio `.co` y SSL Let's Encrypt | `$140.000` | `$140.000` | `$0` | `$420.000` |
| 3. Hardware 2 Sedes: 2 Portátiles Lenovo IdeaPad Slim 3 + 2 Kits (sin IVA) | `$4.200.000` | `$4.200.000` | `$0` | `$4.200.000` |
| 4. Nube y Operación: VPS Akamai/Linode 4 GB + Backups + Monitoreo 24/7 | `$1.632.000` | `$1.632.000` | `$0` | `$4.896.000` |
| 5. Capacitación (`$700k`), **Soporte 10 h/mes (`$4.800k`, `A-1`)** y Gestión Indirecta (`$1.200k`) | `$5.740.000` | **`$6.700.000`** | **`+$960.000`** | **`$16.300.000`** |
| **SUBTOTAL COSTOS DIRECTOS + INDIRECTOS (SIN CONTINGENCIA NI IVA)** | `$27.192.000` | **`$28.152.000`** | **`+$960.000`** | **`$41.296.000`** |
| 6. **Reserva de Contingencia (7 Riesgos EMV = `8,10 %`, Ajuste `A-2`)** | `$2.040.000` | **`$2.280.000`** | **`+$240.000`** | **`$3.460.000`** |
| **COSTO TOTAL BASE CON CONTINGENCIA (SIN IVA)** | `$29.232.000` | **`$30.432.000`** | **`+$1.200.000`** | **`$44.756.000`** |
| Utilidad Comercial (`Margen sobre el precio = 20 %`, fórmula `Costo / 0,80`) | `$7.308.000` | **`$7.608.000`** | `+$300.000` | `$11.189.000` |
| **PRECIO DE VENTA SIN IVA** | `$36.540.000` | **`$38.040.000`** | **`+$1.500.000`** | **`$55.945.000`** |
| IVA (19 % aplicado al final sobre Precio de Venta · Anexo D) | `$6.942.600` | **`$7.227.600`** | `+$285.000` | `$10.629.550` |
| **PRECIO TOTAL DE VENTA CON IVA (OFERTA DEFINITIVA v1.1)** | `$43.482.600` | **`$45.267.600 COP`** | **`+$1.785.000`** | **`$66.574.550 COP`** |

- **Flujo anual v1.1 con IVA:** Año 1 = `$45.267.600` · Año 2 = `$10.653.475` · Año 3 = `$10.653.475` · **Total 36 meses = `$66.574.550 COP`**.

---

## 5. Matriz de Riesgos Actualizada a 7 Riesgos (Sección 9 — Ajuste `A-2`)

| N.º | Riesgo | Causa | Prob. | Impacto (COP) | Valor Esperado (COP) | Respuesta | Responsable |
|---|---|---|---:|---:|---:|---|---|
| **R1** | Cambio de alcance o reglas de fidelización | Volatilidad comercial | 15 % | `$4.000.000` | `$600.000` | Mitigar | `@Juxnmp` |
| **R2** | Caída o cambio de cuotas en Firebase Auth | Dependencia externa SaaS | 10 % | `$5.000.000` | `$500.000` | Mitigar | Backend Senior |
| **R3** | Retraso en entrega de fotos/catálogo | Disponibilidad contraparte | 20 % | `$1.500.000` | `$300.000` | Mitigar | Product Owner |
| **R4** | Indisponibilidad prolongada del VPS | Infraestructura Cloud | 10 % | `$2.000.000` | `$200.000` | Transferir | DevOps |
| **R5** | Actualización `kreait/firebase-php` 5.26 → 7.x | Ciclo de vida Composer | 15 % | `$1.600.000` | `$240.000` | Mitigar | Backend Senior |
| **R6** | Ausencia temporal de un desarrollador | Equipo de 3 personas | 20 % | `$1.000.000` | `$200.000` | Aceptar | `@Juxnmp` |
| **R7** *(Nuevo v1.1)* | **Variación adversa de TRM (> 5 %) o incremento de tarifa VPS Akamai/Linode a 36 m** | Exposición cambiaria USD/COP | **20 %** | **`$1.200.000`** | **`$240.000`** | **Mitigar** *(prepago anual y cláusula TRM)* | **Líder Técnico / Contraparte** |
| | **TOTAL CONTINGENCIA v1.1 (AÑO 1 · 100 % EMV)** | | | | **`$2.280.000 COP`** | **`8,10 %` sobre subtotal (`$28.152.000`)** | |

---

## 6. Garantías, ANS y Condiciones Comerciales Definitivas v1.1 (Secciones 10 a 12)

- **Soporte Técnico y ANS (`06-B6` actualizado):** Garantía correctiva de **6 meses** + bolsa mensual ampliada a **`10 horas/mes`** (`$400.000/mes`, `A-1`). Se mantienen las 4 métricas ANS (`≥ 99,5 %` mensual = máx. `216 min/mes`, catálogo `≤ 3,0 s`, `RPO ≤ 24 h / RTO ≤ 30 min`, primera respuesta Sev. 1 `≤ 4 h`), actualizando la base de crédito de servicio al 10 % de la nueva cuota mensual (`$400.000`).
- **Hitos de Pago Definitivos (`40 % / 30 % / 30 %` sobre `$45.267.600 COP` · Ajuste `A-3`):**
  - **Hito 1 (40 % — Firma y arranque):** **`$18.107.040 COP`**
  - **Hito 2 (30 % — Core funcional Día 30):** **`$13.580.280 COP`**
  - **Hito 3 (30 % — Paso a producción y capacitación Día 47):** **`$13.580.280 COP`**
- **Propiedad Intelectual, Datos y Vigencia:** Cesión patrimonial al pago total (Ley 23/1982 Art. 183), cumplimiento Ley 1581/2012 y oferta vigente por **30 días calendario** desde el `2026-12-04`.
