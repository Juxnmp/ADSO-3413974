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

| Código | Rubro / Concepto | Tipo | Periodicidad | Cantidad (Variante B) | Costo Unitario (COP) | Costo Año 1 / 12 Meses (COP) | Costo Total 36 Meses (COP) |
|---|---|---|---|---|---|---|---|
| **CE-01** | Talento Humano de Desarrollo e Implementación (368 h PERT) | Directo | Único | 1 proyecto | $15.480.000 | **$15.480.000** | **$15.480.000** |
| **CE-02** | Equipos Portátiles de Operación para Sedes (`FT-HW-02`, 1 por sede) | Directo | Único | 2 equipos (2 sedes) | $2.450.000 | **$4.900.000** | **$4.900.000** |
| **CE-03** | Servidor VPS Cloud (2 vCPU, 4 GB RAM, 80 GB NVMe + Backups 14d `FT-HW-01`) | Directo | Recurrente (Mensual) | 12 / 36 meses | $96.000/mes | **$1.152.000** | **$3.456.000** |
| **CE-04** | Dominio Oficial `.co` + Renovación Anual y SSL/TLS (`FT-SW-02`) | Directo | Recurrente (Anual) | 1 / 3 años | $140.000/año | **$140.000** | **$420.000** |
| **CE-05** | Licencias Software Base (Ubuntu, Apache, PHP 8.5, MariaDB, Firebase <50k MAU) | Directo | Recurrente (Anual) | 1 lote | $0 | **$0** | **$0** |
| **CE-06** | Soporte Técnico, Monitoreo SLA 99,5 % y Simulacro Mensual de Restauración | Directo | Recurrente (Mensual) | 12 / 36 meses | $320.000/mes | **$3.840.000** | **$11.520.000** |
| **CE-07** | Capacitación a Operadores y Manuales Técnicos/Usuario (2 Sedes) | Directo | Único | 2 sedes | $350.000/sede | **$700.000** | **$700.000** |
| **CE-08** | Gestión Ágil del Proyecto (Scrum/Kanban), QA Documental y Gastos Indirectos | Indirecto | Único | 1 global | $1.200.000 | **$1.200.000** | **$1.200.000** |
| | **SUBTOTAL COSTOS ESTIMADOS (SIN CONTINGENCIA NI IVA)** | | | | | **$27.412.000** | **$37.676.000** |
| | **Reserva de Contingencia (Suma de Valores Esperados de Riesgos EMV = 6,60 %)** | | | | | **$1.810.000** | **$2.715.000** |
| | **SUBTOTAL CON CONTINGENCIA** | | | | | **$29.222.000** | **$40.391.000** |
| | **IVA (19 % sobre Subtotal con Contingencia · Anexo D)** | | | | | **$5.552.180** | **$7.674.290** |
| | **COSTO TOTAL ESTIMADO CON IVA** | | | | | **$34.774.180 COP** | **$48.065.290 COP** |

- **Verificación contra el Tope de la Variante B ($70.000.000 COP en el primer año):** El costo total del primer año (**$34.774.180 COP**, e incluso el precio de venta comercial con margen del 20 % en el Producto 2 que asciende a **$43.467.725 COP con IVA**) se mantiene **más de $26.500.000 COP por debajo del tope de $70.000.000 COP** de la Variante B.

---

## 4. Lista de Supuestos y Exclusiones de la Estimación

- **Supuestos:** (1) TRM de referencia de **$4.000 COP/USD** (Anexo A); (2) Volumen de usuarios autenticados en Firebase Auth inferior a 50.000 MAU/mes (tramo gratuito); (3) Conectividad a internet de banda ancha existente en las 2 sedes físicas de Tantico Café (Neiva y Pitalito).
- **Exclusiones declaradas:** (1) Comisiones bancarias por transacción de pasarelas de pago externas (Wompi/PayU) y licencias de software contable de terceros (Siigo) o membresía anual de Apple Developer ($99 USD/año), las cuales en caso de contratarse en fases futuras son asumidas directamente por el comercio contratante.
