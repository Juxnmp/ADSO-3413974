# A6 · Estimación Preliminar de Condiciones Económicas (12 y 36 Meses) · CoffeeCol / Tantico Café

**Competencia 220501094 · RAP 593060 · Criterio C6 (Peso 13)**  
**Libro de cálculo con fórmulas vivas:** [`05-A6-estimacion-economica-coffeecol.xlsx`](./05-A6-estimacion-economica-coffeecol.xlsx) (3 hojas enlazadas: `1_Parametros_Variante`, `2_Talento_Humano_10_Modulos`, `3_Estimacion_12_y_36_Meses`).

---

## 1. Método de Estimación Declarado y Rango de Error

- **Método de estimación de esfuerzo utilizado:** **Estimación por Tres Puntos (PERT)** combinada con **Descomposición Modular ascendente (*Bottom-Up* por los 10 módulos del SRS)**, utilizando la fórmula:
  $$E_{PERT} = \frac{O + 4M + P}{6}$$
  donde $O$ es el esfuerzo optimista, $M$ el esfuerzo más probable (calibrado con las horas reales del modelo financiero de la Guía 1) y $P$ el esfuerzo pesimista.
- **Rango de precisión / margen de error de la estimación preliminar:** **$-10\%\text{ a } +15\%$** (correspondiente a una estimación presupuestal con arquitectura y fichas técnicas ya definidas según estándares PMI/PMBOK).

---

## 2. Desglose de Talento Humano (10 Ítems de Esfuerzo PERT — Hoja `2_Talento_Humano_10_Modulos`)

| ID | Módulo / Actividad del Proyecto CoffeeCol | Rol Responsable | $O$ (h) | $M$ (h) | $P$ (h) | Horas PERT $=(O+4M+P)/6$ | Tarifa/Hora (COP) | Costo Directo Único (COP) |
|---|---|---|---|---|---|---|---|---|
| **TH-01** | M1. Levantamiento SRS IEEE 830, Modelo Conceptual y MER 3FN | Analista / Arquitecto | 24 | 30 | 42 | **31,0 h** | $45.000 | **$1.395.000** |
| **TH-02** | M2. Diseño UI/UX Responsivo Bootstrap 5.3 y Mapa SVG del Huila | Diseñador UI/UX | 28 | 35 | 48 | **36,0 h** | $38.000 | **$1.368.000** |
| **TH-03** | M3. Módulo Catálogo Filtrable (5 categorías) y Buscador Asíncrono | Dev Frontend | 30 | 38 | 52 | **39,0 h** | $40.000 | **$1.560.000** |
| **TH-04** | M4. Carrito Persistente (`localStorage`) y Estrategia de Envío | Dev Frontend | 20 | 25 | 36 | **26,0 h** | $40.000 | **$1.040.000** |
| **TH-05** | M5. Checkout Transaccional Atómico (`CheckoutFacade` y `orders.php`) | Dev Backend PHP | 28 | 35 | 48 | **36,0 h** | $45.000 | **$1.620.000** |
| **TH-06** | M6. Autenticación Dual Firebase Auth y JWT Admin HS256 | Dev Backend PHP | 24 | 30 | 42 | **31,0 h** | $45.000 | **$1.395.000** |
| **TH-07** | M7. Perfil, Direcciones, Favoritos y Club de Puntos Tantico | Dev Full-Stack | 32 | 40 | 54 | **41,0 h** | $42.000 | **$1.722.000** |
| **TH-08** | M8. Panel Administrativo SPA (CRUD Productos, Anuncios, Pedidos) | Dev Backend PHP | 45 | 55 | 71 | **56,0 h** | $45.000 | **$2.520.000** |
| **TH-09** | M9. Motor de Reportes Analíticos, 4 Gráficos Chart.js y CSV/PDF | Dev Full-Stack | 24 | 30 | 42 | **31,0 h** | $42.000 | **$1.302.000** |
| **TH-10** | M10. Pruebas Integrales QA, Seguridad, Despliegue VPS y Capacitación | QA Tester / DevOps | 32 | 40 | 54 | **41,0 h** | $38.000 | **$1.558.000** |
| **TOTAL** | **Total Talento Humano (10 Ítems de Ingeniería)** | | **287 h** | **358 h** | **489 h** | **368,0 h** | | **$15.480.000 COP** |

---

## 3. Resumen de Costos a 12 y 36 Meses (Directos/Indirectos y Únicos/Recurrentes — Hoja `3_Estimacion_12_y_36_Meses`)

Todos los precios están expresados en pesos colombianos (COP) **antes de IVA**, aplicando el **IVA del 19 % únicamente al final** sobre *(Subtotal + Contingencia)* conforme al Anexo D de `Rubricas_G3.md`, con TRM de referencia **$4.000 COP/USD** y precios públicos reales verificados el `2026-12-03` (100 % consistentes con el comparativo `B1` y el presupuesto `B2` del Producto 2):

| Código | Categoría | Rubro / Concepto | Tipo | Periodicidad | Cantidad (Variante B) | Costo Unitario sin IVA (COP) | Costo Año 1 / 12 Meses (COP) | Costo Total 36 Meses (COP) |
|---|---|---|---|---|---|---|---|---|
| **CE-01** | Talento Humano | Desarrollo e Ingeniería de Software (368 h PERT — Hoja 2) | Directo | Único | 1 proyecto | $15.480.000 | **$15.480.000** | **$15.480.000** |
| **CE-02** | Licencias | Software Base Open Source (Ubuntu 24.04 LTS, Apache 2.4, PHP 8.5, MariaDB 11.4 LTS) + Firebase Auth (<50k MAU) | Directo | Recurrente (Anual) | 1 / 3 años | $0 | **$0** | **$0** |
| **CE-03** | Licencias | Dominio oficial `.co` (`tanticocafe.co`) + SSL Let's Encrypt (`FT-SW-02`) | Directo | Recurrente (Anual) | 1 / 3 años | $140.000/año | **$140.000** | **$420.000** |
| **CE-04** | Hardware | 2 Portátiles Lenovo IdeaPad Slim 3 16GB/512GB NVMe (`FT-HW-02`, Alkosto $2.368.070 IVA incl. → base sin IVA) | Directo | Único | 2 equipos (2 sedes) | $1.990.000 | **$3.980.000** | **$3.980.000** |
| **CE-05** | Hardware | 2 Kits periféricos y bases refrigerantes para operación en 2 sedes (base sin IVA) | Directo | Único | 2 kits (2 sedes) | $110.000 | **$220.000** | **$220.000** |
| **CE-06** | Nube y Operación | Servidor VPS Cloud Akamai/Linode 4 GB Shared (2 vCPU, 4 GB, 80 GB SSD) + Linode Backups (`$29 USD/mes × $4.000`) | Directo | Recurrente (Mensual) | 12 / 36 meses | $116.000/mes | **$1.392.000** | **$4.176.000** |
| **CE-07** | Nube y Operación | Monitoreo sintético externo 24/7 para verificación de disponibilidad 99,5 % | Directo | Recurrente (Mensual) | 12 / 36 meses | $20.000/mes | **$240.000** | **$720.000** |
| **CE-08** | Capacitación y Soporte | Capacitación a operadores y manuales técnicos/usuario (2 sedes) | Directo | Único | 2 sedes | $350.000/sede | **$700.000** | **$700.000** |
| **CE-09** | Capacitación y Soporte | Soporte técnico, parches seguridad y simulacro mensual de restauración (10 h/mes · Ajuste B5 `A-1`) | Directo | Recurrente (Mensual) | 12 / 36 meses | $400.000/mes | **$4.800.000** | **$14.400.000** |
| **CE-10** | Gestión Indirecta | Gestión ágil Scrum/Kanban, QA documental y gastos administrativos indirectos | Indirecto | Único | 1 global | $1.200.000 | **$1.200.000** | **$1.200.000** |
| | | **SUBTOTAL COSTOS ESTIMADOS (SIN CONTINGENCIA NI IVA)** *(Directos: $26.952.000 · Indirectos: $1.200.000 · Únicos: $21.580.000 · Recurrentes: $6.572.000)* | | | | | **$28.152.000** | **$41.296.000** |
| | Contingencia | **Reserva de Contingencia (Suma exacta EMV de 7 riesgos en v1.1 = 8,10 % sobre subtotal Año 1 · Ajuste B5 `A-2`)** | | | | | **$2.280.000** | **$3.460.000** |
| | | **TOTAL COSTO BASE CON CONTINGENCIA (SIN IVA)** | | | | | **$30.432.000** | **$44.756.000** |
| | Impuestos | **IVA (19 % sobre Subtotal con Contingencia · Anexo D)** | | | | | **$5.782.080** | **$8.503.640** |
| | | **COSTO TOTAL ESTIMADO CON IVA (12 y 36 MESES · v1.1)** | | | | | **$36.214.080 COP** | **$53.259.640 COP** |

- **Verificación contra el Tope de la Variante B ($70.000.000 COP en el primer año):** El costo total del primer año (**$36.214.080 COP**, con rango preliminar `-10 % / +15 %` entre **$32.592.672** y **$41.646.192 COP**), e incluso el precio de venta comercial v1.1 con **margen del 20 % sobre el precio** en el Producto 2 (**$45.267.600 COP con IVA**), cumple holgadamente quedando **$24.732.400 COP por debajo del tope de $70.000.000 COP** (64,67 % de uso del tope).

---

## 4. Lista de Supuestos y Exclusiones de la Estimación

- **Supuestos:** (1) TRM de referencia de **$4.000 COP/USD** (Anexo A); (2) Volumen de usuarios autenticados en Firebase Auth inferior a 50.000 MAU/mes (tramo gratuito); (3) Conectividad a internet de banda ancha existente en las 2 sedes físicas de Tantico Café (Neiva y Pitalito).
- **Exclusiones declaradas:** (1) Comisiones bancarias por transacción de pasarelas de pago externas (Wompi/PayU) y licencias de software contable de terceros (Siigo) o membresía anual de Apple Developer ($99 USD/año), las cuales en caso de contratarse en fases futuras son asumidas directamente por el comercio contratante.
