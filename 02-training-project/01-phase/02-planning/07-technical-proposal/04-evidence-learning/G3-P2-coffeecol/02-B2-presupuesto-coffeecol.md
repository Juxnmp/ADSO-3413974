# B2 · Presupuesto Integral de Software y Hardware (12 y 36 Meses) · CoffeeCol / Tantico Café

**Competencia 220501094 · RAP 593062 · Criterio C2 (Peso 15)**  
**Libro de cálculo con fórmulas vivas (3 hojas enlazadas):** [`02-B2-presupuesto-coffeecol.xlsx`](./02-B2-presupuesto-coffeecol.xlsx) (`1_Riesgos_Contingencia`, `2_Presupuesto_SW_HW`, `3_Flujo_36_Meses`)  
**Coherencia 100 % verificada:** Todas las cifras de costos, cantidades y tarifas coinciden peso a peso con [`G3-P1-coffeecol/05-A6-estimacion-economica-coffeecol.xlsx`](../../G3-P1-coffeecol/05-A6-estimacion-economica-coffeecol.xlsx), con los proveedores ganadores de [`01-B1-comparativo-proveedores.xlsx`](./01-B1-comparativo-proveedores.xlsx) y con la matriz de riesgos y diagrama de despliegue de [`03-B3-propuesta-tecnica-v1.0.md`](./03-B3-propuesta-tecnica-v1.0.md).

---

## 1. Convenciones de Cálculo Aplicadas (Anexo A y Anexo D de `Rubricas_G3.md`)
- **Moneda y TRM:** Pesos colombianos (**COP**), TRM fija de referencia **$4.000 COP/USD**.
- **Separación de rubros:** Software y Hardware/Infraestructura separados explícitamente; clasificación por **Directo/Indirecto** y **Único/Recurrente**, y trazabilidad obligatoria hacia los nodos del diagrama de despliegue (`Nodos 1 a 4`).
- **Reserva de Contingencia (EMV):** Calculada por fórmula `=SUMIF(...)` desde la hoja `1_Riesgos_Contingencia` como la suma exacta de los valores esperados ($Probabilidad \times Impacto$) de los **7 riesgos cubiertos en v1.1** (incluyendo `R7` variación TRM/VPS acordado en `B5`): **`$2.280.000 COP`** en el Año 1 (**`8,10 %`** del subtotal, exactamente dentro del rango recomendado de `5 % a 15 %`).
- **Fórmula de Utilidad / Margen declarada:** **Margen comercial sobre el precio de venta = `20 %`**, aplicado mediante la fórmula oficial del Anexo D:
  $$\text{Precio de Venta sin IVA} = \frac{\text{Costo Total con Contingencia}}{1 - 0,20}$$
- **IVA (19 %):** Aplicado **únicamente al final** sobre el Precio de Venta sin IVA (evitando doble gravamen sobre el hardware cotizado a base sin IVA en B1).

---

## 2. Resumen Ejecutivo del Presupuesto (6 Categorías · Año 1 y 36 Meses)

| ID | Categoría | Rubro / Descripción | SW / HW | Tipo | Periodicidad | Nodo / Componente en Diagrama B3 | Total Año 1 (COP) | Total 36 Meses (COP) |
|---|---|---|---|---|---|---|---:|---:|
| **B2-01** | 1. Talento Humano | Ingeniería y desarrollo de software (368 h PERT · 10 módulos SRS) | Software | Directo | Único | Nodos 1, 2 y 3 (`C1`–`C7`) | `$15.480.000` | `$15.480.000` |
| **B2-02** | 2. Licencias Software | Pila Open Source (Ubuntu 24.04 LTS, Apache 2.4, PHP 8.5, MariaDB 11.4 LTS) + Firebase Auth (<50k MAU) | Software | Directo | Recurrente | Nodos 2, 3 y 4 (`C2`–`C7`) | `$0` | `$0` |
| **B2-03** | 2. Licencias Software | Dominio oficial `.co` (`tanticocafe.co`) + SSL Let's Encrypt | Software | Directo | Recurrente | Nodo 2 (Proxy HTTPS 443) | `$140.000` | `$420.000` |
| **B2-04** | 3. Hardware Sedes | 2 Portátiles Lenovo IdeaPad Slim 3 16GB/512GB NVMe (ganador B1 · base sin IVA `$1.990.000` c/u) | Hardware | Directo | Único | Nodo 1 (2 Sedes: Neiva y Pitalito) | `$3.980.000` | `$3.980.000` |
| **B2-05** | 3. Hardware Sedes | 2 Kits periféricos y bases refrigerantes para operación diaria (sin IVA) | Hardware | Directo | Único | Nodo 1 (2 Sedes: Neiva y Pitalito) | `$220.000` | `$220.000` |
| **B2-06** | 4. Nube y Operación | VPS Cloud Akamai/Linode 4 GB + Linode Backups (`$29 USD/mes × $4.000` · ganador B1) | Hardware / Infra | Directo | Recurrente | Nodos 2 y 3 (App + BD `TCP 3306`) | `$1.392.000` | `$4.176.000` |
| **B2-07** | 4. Nube y Operación | Monitoreo sintético externo 24/7 para verificación de ANS 99,5 % | Hardware / Infra | Directo | Recurrente | Nodo 2 (Verificación SLA) | `$240.000` | `$720.000` |
| **B2-08** | 5. Capacitación y Soporte | Capacitación presencial/virtual a operadores y manuales (2 sedes) | Software | Directo | Único | Transversal (`C1`–`C6` · 2 Sedes) | `$700.000` | `$700.000` |
| **B2-09** | 5. Capacitación y Soporte | Soporte técnico, parches seguridad y simulacro mensual de restauración (**10 h/mes · Ajuste B5 `A-1`**) | Software | Directo | Recurrente | Nodos 2 y 3 (Operación ANS) | `$4.800.000` | `$14.400.000` |
| **B2-10** | 5. Capacitación y Soporte | Gestión ágil Scrum/Kanban, QA documental y gastos administrativos indirectos | Software | Indirecto | Único | *Excluido de nodo físico (Gestión proyecto)* | `$1.200.000` | `$1.200.000` |
| | | **SUBTOTAL COSTOS DIRECTOS + INDIRECTOS (SIN CONTINGENCIA NI IVA)** | *SW: `$22.320.000` · HW/Infra: `$5.832.000`* | *Dir: `$26.952.000` · Ind: `$1.200.000`* | *Ún: `$21.580.000` · Rec: `$6.572.000`* | | **`$28.152.000`** | **`$41.296.000`** |
| **B2-11** | 6. Contingencia | **Reserva de Contingencia = Suma EMV de 7 Riesgos v1.1 (`8,10 %` del subtotal Año 1 · Ajuste B5 `A-2`)** | Transversal | Directo | Según riesgo | Nodos 1–4 (`R1` a `R7`) | **`$2.280.000`** | **`$3.460.000`** |
| | | **COSTO TOTAL BASE CON CONTINGENCIA (SIN IVA)** | | | | | **`$30.432.000`** | **`$44.756.000`** |
| | Utilidad / Margen | **Utilidad Comercial (`Margen sobre el precio = 20 %`)** | | | | `Precio - Costo` | **`$7.608.000`** | **`$11.189.000`** |
| | Precio de Venta | **PRECIO DE VENTA SIN IVA (`= Costo / (1 - 0,20)`)** | | | | Anexo D | **`$38.040.000`** | **`$55.945.000`** |
| | Impuestos | **IVA (19 % aplicado al final sobre Precio de Venta · Anexo D)** | | | | `= Precio sin IVA × 0,19` | **`$7.227.600`** | **`$10.629.550`** |
| | **OFERTA FINAL v1.1** | **PRECIO TOTAL DE VENTA CON IVA (COFFEECOL / TANTICO CAFÉ · v1.1)** | | | | | **`$45.267.600 COP`** | **`$66.574.550 COP`** |

---

## 3. Verificación contra el Tope Presupuestal de la Variante B y Flujo a 36 Meses (v1.1)
- **Tope Primer Año (Variante B):** `$70.000.000 COP`.
- **Precio de Venta Primer Año con IVA (v1.1):** **`$45.267.600 COP`** (**`64,67 %`** del tope → **`$24.732.400 COP` de holgura** disponibles; variación de `+$1.785.000` frente a v1.0 `$43.482.600` por los ajustes `A-1` y `A-2` de `B5`).
- **Flujo anual de precio con IVA (Hoja `3_Flujo_36_Meses`):**
  - **Año 1 (Meses 1–12):** `$45.267.600 COP` (inversión inicial de desarrollo + hardware 2 sedes + primer año de operación y soporte 10 h/mes).
  - **Año 2 (Meses 13–24):** `$10.653.475 COP` (operación cloud, dominio, monitoreo, soporte 10 h/mes y contingencia operativa R2+R4+R5+R7).
  - **Año 3 (Meses 25–36):** `$10.653.475 COP` (misma operación recurrente sin inversión en hardware).
  - **Total Acumulado 36 Meses con IVA (v1.1):** **`$66.574.550 COP`**.
