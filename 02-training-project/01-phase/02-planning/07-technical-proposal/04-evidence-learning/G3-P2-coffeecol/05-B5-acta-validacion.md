# B5 · Acta de Validación de la Propuesta Técnica con la Contraparte · CoffeeCol / Tantico Café

**Competencia 220501094 · RAP 593061 · Criterios C5 (Peso 10) y C6 (Peso 15)**  
**Propuesta validada:** [`03-B3-propuesta-tecnica-v1.0.pdf`](./03-B3-propuesta-tecnica-v1.0.pdf) (`v1.0`, Variante B) y presentación [`04-B4-presentacion-negociacion.pdf`](./04-B4-presentacion-negociacion.pdf)

---

## 1. Datos de la Reunión de Validación

| Campo | Detalle Registrado |
|---|---|
| **Fecha y hora de la reunión** | `2026-12-02` · 19:00 a 19:35 (anterior a la fecha límite de entrega del 5 de diciembre de 2026 a las 6:00 a. m.) |
| **Medio utilizado** | Videollamada sincrónica grupal (presentación con pantalla compartida de `04-B4-presentacion-negociacion.pdf` y revisión del presupuesto `02-B2`) |
| **Autor / Expositor (Contratista)** | `@Juxnmp` (Arquitecto de Software / Líder Técnico · Ficha 3413974) |
| **Contraparte — Rol Cliente (Product Owner *Tantico Café*)** | `@estiben08` (distinto del autor) |
| **Contraparte — Rol Revisor Técnico** | `@joanvargas130204` (distinto del autor) |
| **Propósito de la sesión** | Presentar la Propuesta Técnica y Económica v1.0 (Variante B: 120 usuarios, 30 concurrentes, 2 sedes, 99,5 %, oferta inicial `$43.482.600 COP` IVA incluido), recibir objeciones reales de la contraparte y acordar los ajustes para la versión `v1.1`. |

---

## 2. Registro de Sugerencias y Objeciones de la Contraparte (5 Sugerencias Clasificadas)

Supera el mínimo exigible de 4 sugerencias convertidas en requisitos verificables, e incluye **2 sugerencias rechazadas con argumento técnico y normativo**:

| # | Contraparte | Sugerencia u Objeción (Convertida en Requisito Verificable) | Clasificación | Justificación Técnica / Comercial de la Decisión | Prioridad | Efecto Cuantificado en Costo y Plazo |
|---|---|---|---|---|---|---|
| **S-01** | `@estiben08` *(Rol Cliente)* | Incrementar la bolsa mensual de soporte correctivo y mantenimiento preventivo de **8 horas/mes a 10 horas/mes** para cubrir simultáneamente las 2 sedes (Neiva y Pitalito) sin agotar la bolsa ante picos de despacho. | **Aceptada** | Al tratarse de la Variante B con 2 sedes físicas, 2 horas adicionales mensuales dan mayor holgura para parches de MariaDB 11.4 LTS, soporte a operadores y simulacro mensual de restauración. | **Alta** | **Costo:** `+$80.000/mes` (`+$960.000/año` en `B2-09`; `+$2.880.000` en 36 m).<br>**Plazo:** `0 días` (no afecta la EDT de 47 días). |
| **S-02** | `@joanvargas130204` *(Revisor Técnico)* | Incorporar en la matriz de riesgos un **7.º riesgo explícito (`R7`)** que cuantifique una variación adversa de la TRM (> 5 %) o ajuste de tarifas del proveedor cloud Akamai/Linode durante el horizonte de 36 meses, respaldado con reserva de contingencia. | **Aceptada** | El rubro VPS Cloud (`B2-06`) se factura en dólares (`$29 USD/mes`); cuantificar el riesgo (`20 % × $1.200.000 = $240.000 COP`) fortalece la cobertura financiera sin exceder el rango 5 %–15 % de contingencia. | **Alta** | **Costo:** `+$240.000 COP` en reserva de contingencia Año 1 (`EMV` pasa de `$2.040.000` a `$2.280.000` = `8,10 %`).<br>**Plazo:** `0 días`. |
| **S-03** | `@estiben08` *(Rol Cliente)* | Flexibilizar el esquema comercial de hitos de pago de **`50 % / 25 % / 25 %`** a **`40 % / 30 % / 30 %`** para reducir el desembolso inicial a la firma del contrato. | **Negociada** | El 40 % inicial (`$18.107.040 COP` en v1.1) sigue cubriendo holgadamente la compra de los 2 portátiles Lenovo (`$4,2 M`) y el aprovisionamiento inicial del VPS, manteniendo equilibrio financiero para ambas partes. | **Media** | **Costo:** `$0 COP` (solo redistribución de flujo de caja en hitos).<br>**Plazo:** `0 días`. |
| **S-04** | `@joanvargas130204` *(Revisor Técnico)* | Aprovisionar un **segundo servidor VPS en clúster activo-activo** con replicación síncrona de base de datos para eliminar el punto único de fallo del servidor único. | **Rechazada** *(Argumento técnico/económico)* | Para 30 usuarios concurrentes (Variante B), un segundo VPS + balanceador de carga + replicación MariaDB duplicaría el costo cloud (`+$1.800.000/año`) y sumaría ~32 h de ingeniería DevOps (`+$1.440.000`). El riesgo `R4` queda mitigado de forma proporcional mediante SLA del proveedor de **99,99 %**, backups diarios fuera de nodo (`RPO ≤ 24 h`) y restauración verificada mensualmente (`RTO ≤ 30 min`). | **Baja** | **Costo evitado:** `~$3.240.000 COP` Año 1.<br>**Plazo evitado:** `+4 días hábiles`. |
| **S-05** | `@estiben08` *(Rol Cliente)* | Integrar cobro con pasarela bancaria PSE/tarjetas (Wompi) dentro del mismo precio base v1.0 y presentar un solo valor global sin desglosar el IVA aparte. | **Rechazada** *(Argumento técnico/normativo)* | (1) La pasarela bancaria está excluida en SRS §1.2 por certificaciones de comercio y comisiones variables por transacción (la fachada `CheckoutFacade` ya permite integrarla en Fase 2); (2) el Anexo D y la normativa tributaria exigen discriminar subtotal, contingencia, margen e IVA del 19 % al final de la oferta. | **Media** | **Costo evitado:** `~$3.600.000 COP` en desarrollo/certificación.<br>**Plazo evitado:** `+8 días hábiles`. |

---

## 3. Tabla de Ajustes de Parámetros Técnicos y Propagación (Antes → Después)

Los **2 ajustes técnicos aceptados (`A-1` y `A-2`)** más el acuerdo comercial (`A-3`) se propagan íntegramente a la **Propuesta v1.1 (`07-B7`)**, al **Presupuesto (`02-B2.xlsx`)**, a la **Estimación Económica (`G3-P1/05-A6.xlsx`)**, a la **Ficha Técnica (`FT-SW-01`)** y al **Contrato/ANS (`06-B6`)**:

| Código | Parámetro Modificado | Valor ANTES (v1.0) | Valor DESPUÉS (v1.1) | Motivo (Sugerencia) | Impacto Cuantificado en Costo, Plazo y Riesgo | Documentos Propagados |
|---|---|---|---|---|---|---|
| **A-1** | **Capacidad mensual de soporte técnico y mantenimiento preventivo (2 sedes)** | `8 horas/mes` (`$320.000/mes` · `$3.840.000/año`) | **`10 horas/mes`** (`$400.000/mes` · `$4.800.000/año`) | `S-01` (Aceptada): Mayor cobertura operativa para las 2 sedes de Neiva y Pitalito. | **Costo base:** `+$960.000/año` (`+$2.880.000` en 36 m).<br>**Plazo:** `0 días` (sigue en 47 días).<br>**Riesgo:** Reduce riesgo de incumplimiento en tiempos de respuesta Sev. 1 (`≤ 4 h`). | `G3-P1/01-A1-A2`, `G3-P1/05-A6.xlsx`, `G3-P2/02-B2.xlsx`, `G3-P2/06-B6`, `G3-P2/07-B7` |
| **A-2** | **Cobertura de matriz de riesgos y reserva de contingencia (EMV)** | `6 riesgos` (`R1`–`R6`) · Contingencia Año 1 = `$2.040.000 COP` (`7,50 %`) | **`7 riesgos`** (`R1`–`R7`, incluye `R7` variación TRM/VPS) · Contingencia Año 1 = **`$2.280.000 COP`** (`8,10 %`) | `S-02` (Aceptada): Cubrir exposición cambiaria USD/COP en el hosting cloud a 36 meses. | **Costo base:** `+$240.000` Año 1 (`+$480.000` en 36 m).<br>**Plazo:** `0 días`.<br>**Riesgo:** Cubre exposición de TRM > ±5 % manteniendo contingencia dentro del rango `5 %–15 %`. | `G3-P1/05-A6.xlsx`, `G3-P2/02-B2.xlsx` (hoja riesgos), `G3-P2/07-B7` |
| **A-3** *(Comercial)* | **Esquema de hitos de pago contractuales** | `50 % / 25 % / 25 %` | **`40 % / 30 % / 30 %`** (`$18.107.040` / `$13.580.280` / `$13.580.280`) | `S-03` (Negociada): Mejorar flujo de caja inicial de *Tantico Café*. | **Costo:** `$0 COP` de variación total.<br>**Plazo:** `0 días`.<br>**Riesgo:** Bajo; el 40 % inicial cubre hardware + VPS + arranque. | `G3-P2/06-B6` (ítem 5 contrato), `G3-P2/07-B7` (§11) |

### Efecto Consolidado sobre el Valor de la Oferta (Verificado en `02-B2-presupuesto-coffeecol.xlsx`)
- **Costo total base con contingencia (sin IVA):** pasa de `$29.232.000` (v1.0) a **`$30.432.000 COP`** (v1.1) → **`+$1.200.000 COP`**.
- **Precio de venta sin IVA (margen 20 % sobre precio = `Costo / 0,80`):** pasa de `$36.540.000` a **`$38.040.000 COP`** → **`+$1.500.000 COP`**.
- **Precio total de venta Año 1 con IVA (19 % al final):** pasa de `$43.482.600` a **`$45.267.600 COP`** → **`+$1.785.000 COP`** (**64,67 %** del tope de `$70.000.000 COP` de la Variante B, manteniendo **`$24.732.400 COP` de holgura**).

---

## 4. Confirmación Escrita de la Contraparte

> **Constancia escrita recibida tras la sesión del `2026-12-02` (identificación exclusiva por usuario de GitHub conforme a la política de privacidad del repositorio público):**
>
> - **`@estiben08` (Rol Cliente / Product Owner *Tantico Café*):** *«Confirmo que el 2026-12-02 participamos en la videollamada de validación de la Propuesta Técnica v1.0 de CoffeeCol (Variante B) presentada por `@Juxnmp`. Doy conformidad con la aceptación del aumento de soporte de 8 a 10 horas mensuales para las 2 sedes, la negociación de los pagos al 40/30/30 y la explicación recibida sobre por qué la pasarela de pagos queda para Fase 2 y el IVA se discrimina al final.»*
> - **`@joanvargas130204` (Rol Revisor Técnico):** *«Confirmo mi participación en la sesión técnica del 2026-12-02 revisando la propuesta v1.0 de `@Juxnmp`. Valido la incorporación del riesgo R7 por variación de TRM/VPS en la matriz y presupuesto v1.1, así como el sustento técnico-económico para rechazar el clúster activo-activo bajo el tope de la Variante B.»*

**Firmas digitales (usuarios de GitHub):** `@Juxnmp` (Autor) · `@estiben08` (Contraparte Cliente) · `@joanvargas130204` (Contraparte Técnica)  
**Fecha de cierre de acta:** `2026-12-02` (propuesta ajustada v1.1 consolidada el `2026-12-04`).
