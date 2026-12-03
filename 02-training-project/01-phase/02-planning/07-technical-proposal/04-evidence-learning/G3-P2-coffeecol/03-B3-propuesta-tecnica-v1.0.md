# Propuesta Técnica y Económica · Plataforma Web CoffeeCol / Tantico Café (v1.0)

**Código de Documento:** `PT-COFFEECOL-G3-V1.0`  
**Proyecto Formativo:** CoffeeCol / Tantico Café — E-Commerce y Club de Fidelización de Café Especial del Huila  
**Competencia:** 220501094 · Estructurar propuesta técnica de servicio de tecnología de la información (RAP 593062 y 593061)  
**Autor (GitHub):** `@Juxnmp` · **Ficha:** 3413974 (ADSO — SENA CIES Neiva)  
**Variante del Escenario Aplicada (Anexo A):** **Variante B** (`120` usuarios totales · `30` concurrentes en pico · `2` sedes: Neiva y Pitalito · `99,5 %` disponibilidad mensual · Tope primer año `$70.000.000 COP`)  
**Fecha de Emisión:** `2026-12-03` · **Vigencia de la Oferta:** `30 días calendario` (hasta `2027-01-02`) · **Versión:** `1.0`

---

## 1. Resumen Ejecutivo

La presente propuesta técnica y económica formaliza la solución integral para diseñar, construir, aprovisionar, desplegar y soportar la plataforma web de comercio electrónico, trazabilidad de origen y fidelización por puntos **CoffeeCol / Tantico Café**, orientada a productores y comercialización directa de café de especialidad del departamento del Huila.

Con el fin de garantizar una especificación rigurosa y auditable, la solución se dimensiona bajo los parámetros de la **Variante B** del Anexo A (adoptada explícitamente como supuesto individual del ejercicio): atención a **120 usuarios activos**, soporte de **30 usuarios concurrentes en hora pico**, operación sincronizada en **2 sedes físicas (Neiva y Pitalito)**, disponibilidad mensual comprometida de **≥ 99,5 %** (máximo 216 minutos de indisponibilidad mensual) y un techo presupuestal de primer año de **$70.000.000 COP**.

El valor total de la oferta comercial para el **Año 1 (implementación llave en mano + 2 estaciones portátiles Lenovo para las sedes + 12 meses de servidor VPS Cloud Akamai/Linode con backups automáticos + dominio `.co` + capacitación + soporte 8 h/mes + reserva de contingencia ligada a riesgos)** asciende a **`$43.482.600 COP` IVA incluido** (`$36.540.000 COP` antes de IVA, aplicando margen comercial del 20 % sobre el precio e IVA del 19 % al final conforme al Anexo D). Esta cifra representa apenas el **62,12 % del tope de la Variante B**, generando una holgura presupuestal de **`$26.517.400 COP`**. El plazo de ejecución es de **47 días hábiles** con una ruta crítica matemáticamente calculada y entregas verificables por hitos bajo el marco ágil **Scrum + Kanban**.

---

## 2. Entendimiento de la Necesidad del Negocio

El sector cafetero de especialidad en el Huila enfrenta tres brechas operativas y comerciales documentadas en el Informe de Requisitos (SRS IEEE 830, `54 RF` y `22 RNF`) del proyecto **CoffeeCol / Tantico Café**:

1. **Dependencia de intermediarios y baja visibilidad de origen:** Los caficultores y la marca *Tantico Café* carecen de un canal digital propio que comunique el perfil de taza, puntaje SCA y procedencia geográfica de los **37 municipios cafeteros del Huila** (`RF-002`, `RF-006`).
2. **Gestión manual de pedidos y riesgo de inconsistencias financieras:** La recepción informal de pedidos por mensajería dificulta controlar precios vigentes, calcular reglas de despacho (`$12.000 COP` estándar o gratis por compras superiores a `$150.000 COP`, `RF-014`) y evitar alteraciones de totales desde el navegador del comprador (`RNF-006`).
3. **Ausencia de retención automatizada y analítica gerencial en las 2 sedes:** Sin un club de fidelización estructurado (niveles *Espresso, Plata y Oro*, bono anual de cumpleaños y canje de cupones, `RF-038` a `RF-042`) ni un panel centralizado con indicadores de ventas en tiempo real (`RF-051` a `RF-054`), la gerencia no dispone de información oportuna para decidir compras de microlotes ni campañas comerciales.

La solución propuesta resuelve estas tres brechas integrando la tienda virtual B2C, el motor de fidelización transaccional y el panel administrativo en una sola plataforma en la nube, accesible simultáneamente desde las sedes de **Neiva** y **Pitalito** y por los clientes en línea.

---

## 3. Alcance de la Solución: Inclusiones, Exclusiones y Supuestos

### 3.1 Inclusiones (Dentro del Alcance de la v1.0)
- **Módulo de Vitrina y Catálogo (`RF-001` a `RF-010`):** Pantalla de bienvenida, mapa interactivo vectorial SVG de los 37 municipios del Huila, carrusel de aliados, modal de anuncios promocionales y catálogo filtrable en 5 categorías (*Tueste Claro, Medio, Oscuro, Cápsulas y Origen Especial*) con carga ≤ 3,0 s (`RNF-001`).
- **Carrito Persistente y Checkout Transaccional (`RF-011` a `RF-022`):** Carrito en `localStorage` (`≤ 500 ms`), limpieza automática de ítems huérfanos, estrategia de envío (`$12.000` / `$0 > $150.000`), recálculo obligatorio de precios en el servidor (`RNF-006`), generación de orden única `TAN-YYYYMMDD-NNNN` y persistencia ACID (`RNF-015`).
- **Autenticación Híbrida y Seguridad (`RF-023` a `RF-029`):** Acceso de clientes vía Google Sign-In y *Magic Link* (Firebase Auth) y acceso administrativo con hash `bcrypt` costo 10, token JWT HS256 (TTL 1 h) y bloqueo por fuerza bruta (5 intentos cada 15 minutos).
- **Perfil, Direcciones, Favoritos y Club de Fidelización (`RF-030` a `RF-042`):** Historial de pedidos, libreta de direcciones, lista de favoritos, acumulación de puntos (`1 pto / $1.000 COP`), niveles *Espresso/Plata/Oro*, bono anual de 100 pts por cumpleaños y canje de 3 recompensas con emisión de cupón.
- **Contacto Comercial y Panel Administrativo SPA (`RF-043` a `RF-054`):** Formulario para caficultores/aliados, CRUD de productos e imágenes, gestión de anuncios, cambio de estado de pedidos (`PATCH`), consulta de clientes y panel analítico con 4 gráficos `Chart.js v4` y exportación CSV/PDF (`Dompdf`) en `< 5 s`.
- **Infraestructura, Hardware y Operación Año 1:** Aprovisionamiento de 1 VPS Cloud **Akamai/Linode 4 GB + Linode Backups**, dominio `.co` + SSL Let's Encrypt, base de datos **MariaDB 11.4 LTS** (10 tablas en 3FN), monitoreo externo 24/7, suministro de **2 equipos portátiles Lenovo IdeaPad Slim 3** (con kits periféricos) para Neiva y Pitalito, capacitación y 8 h/mes de soporte.

### 3.2 Exclusiones Explícitas (Fuera del Alcance de la v1.0)
1. **Pasarela de pagos bancaria en línea (PSE / tarjetas vía Wompi o PayU):** Excluida de la v1.0 según SRS §1.2; la arquitectura (`CheckoutFacade`) queda lista para acoplar `IPasarelaPago` en Fase 2.
2. **Facturación electrónica ante DIAN / integración con ERP Siigo Cloud:** Excluida del valor base; si el cliente la solicita, se cotizará aparte y la suscripción de Siigo corre por cuenta del contratante.
3. **Aplicaciones móviles nativas (iOS / Android) y cuenta Apple Developer (`$99 USD/año`):** La plataforma entrega experiencia móvil completa mediante diseño responsivo (`360–1920 px`), sin compilación de apps nativas.
4. **Conectividad a internet fija en las sedes y producción fotográfica de nuevos cafés:** A cargo del contratante.

### 3.3 Supuestos Operativos y Financieros
- **TRM de referencia:** `$4.000 COP/USD` (Anexo A); variaciones superiores al ±5 % al momento de la firma requieren ajuste proporcional del componente cloud.
- **Tramo gratuito de identidad:** El volumen mensual estimado de clientes autenticados (`~2.400 MAU/mes`) permanece por debajo del límite gratuito de `50.000 MAU/mes` de Google Firebase Authentication.
- **Disponibilidad de la contraparte:** El representante de *Tantico Café* entregará catálogo base, logotipos y validaciones de sprint dentro de los 3 días hábiles siguientes a cada solicitud.

---

## 4. Solución Técnica y Arquitectura a Implementar

La solución implementa una **Arquitectura en Tres Capas Estrictas (Presentación → Lógica de Negocio y Seguridad → Persistencia Relacional)** sin saltos de capa, reutilizando y ajustando la vista arquitectónica y de despliegue elaborada en `G2-P1-coffeecol` (`03-A4` y `05-A6`) para incorporar las decisiones específicas de la Guía 3 (Variante B, 2 sedes físicas, VPS Akamai/Linode Miami y actualización de MariaDB 10.4 EOL a **MariaDB 11.4 LTS** con soporte comunitario activo hasta mayo de 2029):

![Diagrama de Arquitectura y Despliegue en Producción CoffeeCol](./03-B3-diagrama-despliegue-coffeecol.png)

### 4.1 Decisiones Clave de Arquitectura y Componentes (`C1` a `C7`)
- **Nodo 1 (Clientes y 2 Sedes — Neiva y Pitalito):** Ejecuta la interfaz responsiva Bootstrap 5.3 (`C1`), el mapa SVG y el carrito local. Las 2 estaciones portátiles **Lenovo IdeaPad Slim 3** (16 GB RAM, 512 GB NVMe) operan el panel administrativo vía navegador sobre `HTTPS / TLS 1.3 (Puerto 443)`.
- **Nodo 2 (Servidor de Aplicación — Akamai/Linode 4 GB Miami):** Ubuntu Server 24.04 LTS con Apache 2.4 + PHP 8.5 POO. Aloja el middleware de autenticación JWT y limitador de intentos (`C2`), catálogo y anuncios (`C3`), el orquestador transaccional de compras con patrones GoF **Facade (`CheckoutFacade`)** y **Strategy (`IEstrategiaEnvio`)** (`C4`), fidelización (`C5`), reportes (`C6`) y el gestor único PDO con patrón **Singleton (`ConexionPdo`)** (`C7`).
- **Nodo 3 (Base de Datos Transaccional — MariaDB 11.4 LTS InnoDB):** Escucha exclusivamente en interfaz privada `127.0.0.1:3306` (puerto bloqueado en el firewall externo). Aloja el esquema normalizado en **3FN de 10 tablas, 9 `FOREIGN KEY` con acciones `ON DELETE` y 17 restricciones `CHECK`** validado sin errores en `G2-P2-coffeecol`.
- **Nodo 4 (Google Firebase Authentication) y Servicios de Respaldo/Monitoreo:** Autenticación federada OAuth 2.0 / *Magic Link* vía `HTTPS 443`, copias automáticas diarias (`mysqldump` 02:00 a. m. + Linode Backups) y sonda sintética externa cada 5 minutos para auditar el cumplimiento del **99,5 %** mensual.

---

## 5. Especificaciones Técnicas, Normatividad y Licenciamiento

El detalle completo de las especificaciones técnicas verificables reposa en la carpeta del Producto 1 ([`G3-P1-coffeecol/`](../../G3-P1-coffeecol/)):
- **Formato propio (14 campos) y 4 Fichas Técnicas (`01-A1-A2`):** `FT-SW-01` (Plataforma propia CoffeeCol, 7 características medibles), `FT-SW-02` (Pila Apache 2.4 + PHP 8.5 + MariaDB 11.4 LTS, 6 características), `FT-HW-01` (VPS Cloud ≥ 2 vCPU, ≥ 4 GB RAM, ≥ 80 GB SSD, 7 características) y `FT-HW-02` (2 portátiles ≥ 16 GB RAM, ≥ 512 GB NVMe, 6 características), todas sin exigir marcas comerciales como requisito.
- **Referente Legal y Estándares (`02-A3`):** Cumplimiento trazable y verificado en fuente oficial (`2026-12-03`) de la **Ley 1581 de 2012** y Decreto 1074 de 2015 (*Habeas Data*), **Ley 23 de 1982** y Decreto 1360 de 1989 (Derechos de Autor), **Decisión Andina 351 de 1993**, **ISO/IEC 25010:2011**, y **Ley 527 de 1999 + Ley 1273 de 2009**, separado de las reglas internas de `CoffeeCol_Normativa.docx`.
- **Dimensionamiento de Licencias (`03-A4`):** 7 componentes dimensionados con fórmula desde la Variante B (`$0 COP` en SO/BD/backend Open Source y Firebase Auth) + auditoría de **8 dependencias reales** de `composer.json` y frontend (`MIT`, `BSD-3-Clause` y `LGPLv2.1` sin modificar), 100 % compatibles con entrega comercial.
- **Capacidad Técnica (`04-A5`):** 7 parámetros calculados (`20 req/s` y `2,44 GB` RAM en pico; `18,61 GB` de almacenamiento a 36 meses frente a 80 GB SSD; `36 Mbps` pico frente a 1 Gbps; `216 min/mes` máximo de caída; `RPO ≤ 24 h`; `RTO ≤ 30 min`).

---

## 6. Metodología, EDT, Cronograma y Ruta Crítica Calculada

El proyecto se ejecuta bajo la metodología híbrida **Scrum + Kanban** (seleccionada en `G1-P1`), organizada en 5 sprints de 2 semanas y seguimiento visual en tablero Kanban con límite WIP. La Estructura de Desglose del Trabajo (EDT) consta de **10 tareas técnicas** con dependencias explícitas, cálculo de tiempos tempranos (`ES/EF`), tiempos tardíos (`LS/LF`), **holgura total (`H = LS - ES`)** y **ruta crítica exacta**:

- **Duración total del proyecto:** **`47 días hábiles`** (~9,5 semanas laborales).
- **Ruta Crítica (`Holgura = 0`):** **`T1 → T2 → T3 → T5 → T7 → T8 → T9 → T10`** (8 tareas críticas; cualquier retraso en ellas desplaza la fecha de salida a producción).
- **Tareas con holgura disponible:** `T4` (holgura = **20 días hábiles**) y `T6` (holgura = **1 día hábil**).

| ID | Tarea de la EDT (Entregable) | Duración (días) | Predecesoras | ES | EF | LS | LF | Holgura (`LS-ES`) | ¿Crítica? | Hito |
|---|---|---:|---|---:|---:|---:|---:|---:|---|---|
| **T1** | Análisis de requisitos, SRS IEEE 830 y casos de uso | 5 | — | 0 | 5 | 0 | 5 | **0** | **SÍ** | H1 (Firma y Kickoff) |
| **T2** | Diseño de arquitectura 3 capas, patrones GoF y MER 3FN | 6 | `T1` | 5 | 11 | 5 | 11 | **0** | **SÍ** | |
| **T3** | Implementación BD MariaDB 11.4 LTS (10 tablas, FK, CHECK) | 4 | `T2` | 11 | 15 | 11 | 15 | **0** | **SÍ** | |
| **T4** | Frontend vitrina, mapa SVG 37 municipios, catálogo y carrito | 8 | `T2` | 11 | 19 | 31 | 39 | **20** | No | |
| **T5** | Backend checkout transaccional (`CheckoutFacade`, `Strategy`) | 10 | `T3` | 15 | 25 | 15 | 25 | **0** | **SÍ** | |
| **T6** | Autenticación dual Firebase Auth + JWT HS256 Admin | 5 | `T5` | 25 | 30 | 26 | 31 | **1** | No | H2 (Core funcional · Día 30) |
| **T7** | Perfil de usuario, direcciones, favoritos y club de puntos | 6 | `T5` | 25 | 31 | 25 | 31 | **0** | **SÍ** | |
| **T8** | Panel administrativo SPA, CRUD productos/pedidos y reportes | 8 | `T6, T7` | 31 | 39 | 31 | 39 | **0** | **SÍ** | |
| **T9** | Pruebas integrales QA (54 RF), seguridad OWASP y carga 30 conc. | 5 | `T4, T8` | 39 | 44 | 39 | 44 | **0** | **SÍ** | |
| **T10** | Aprovisionamiento VPS, entrega 2 portátiles y capacitación sedes | 3 | `T9` | 44 | 47 | 44 | 47 | **0** | **SÍ** | H3 (Paso a Prod. · Día 47) |

---

## 7. Equipo de Trabajo y Roles

El equipo técnico está conformado por **3 especialistas ADSO** con dedicación coordinada y matriz de responsabilidades claras:

| Rol en el Proyecto | Responsable (Perfil) | Responsabilidades Principales y Tareas EDT |
|---|---|---|
| **Arquitecto de Software / Líder Técnico / Backend Senior** | `@Juxnmp` | Gobierno arquitectónico 3 capas, modelado 3FN MariaDB 11.4 LTS, `CheckoutFacade`, seguridad JWT/PDO, estimación y validación contractual (`T1, T2, T3, T5, T6, T10`). |
| **Desarrollador Frontend & Especialista UI/UX** | Integrante Equipo 2 | Maquetación responsiva Bootstrap 5.3, mapa vectorial SVG 37 municipios, carrito `localStorage`, panel administrativo SPA y gráficos Chart.js v4 (`T2, T4, T8`). |
| **Desarrollador Full-Stack / QA & DevOps** | Integrante Equipo 3 | Módulo de perfil/direcciones/fidelización (`T7`), exportación CSV/PDF, pruebas de carga y seguridad OWASP (`T9`), configuración VPS Akamai/Linode, backups y soporte mensual (`T10`). |

---

## 8. Resumen de Costos, Proveedores y Presupuesto

El análisis comparativo de proveedores y el presupuesto detallado con fórmulas vivas se entregan en [`01-B1-comparativo-proveedores.xlsx`](./01-B1-comparativo-proveedores.xlsx) y [`02-B2-presupuesto-coffeecol.xlsx`](./02-B2-presupuesto-coffeecol.xlsx), completamente sincronizados con `G3-P1/05-A6`:

| Concepto Financiero (Variante B · COP · TRM $4.000) | Año 1 (12 Meses) | Acumulado 36 Meses |
|---|---:|---:|
| 1. Talento Humano de Desarrollo (368 h PERT · 10 módulos · Software, Directo, Único) | `$15.480.000` | `$15.480.000` |
| 2. Licencias Software Base (`$0`) + Dominio `.co` y SSL Let's Encrypt (Software, Directo, Recurrente) | `$140.000` | `$420.000` |
| 3. Hardware en 2 Sedes: 2 Portátiles Lenovo IdeaPad Slim 3 + 2 Kits (Hardware, Directo, Único, sin IVA) | `$4.200.000` | `$4.200.000` |
| 4. Nube y Operación: VPS Akamai/Linode 4 GB + Backups + Monitoreo 24/7 (Infra, Directo, Recurrente) | `$1.632.000` | `$4.896.000` |
| 5. Capacitación 2 Sedes (`$700k`), Soporte 8 h/mes (`$3.840k`) y Gestión Indirecta (`$1.200k`) | `$5.740.000` | `$13.420.000` |
| **SUBTOTAL COSTOS DIRECTOS + INDIRECTOS (SIN CONTINGENCIA NI IVA)** | **`$27.192.000`** | **`$38.416.000`** |
| 6. Reserva de Contingencia (Suma exacta EMV de los 6 riesgos de la Sección 9 = `7,50 %`) | `$2.040.000` | `$2.980.000` |
| **COSTO TOTAL BASE CON CONTINGENCIA (SIN IVA)** | **`$29.232.000`** | **`$41.396.000`** |
| Utilidad Comercial (`Margen sobre el precio = 20 %`, fórmula `Costo / (1 - 0,20)`) | `$7.308.000` | `$10.349.000` |
| **PRECIO DE VENTA SIN IVA** | **`$36.540.000`** | **`$51.745.000`** |
| IVA (19 % aplicado al final sobre Precio de Venta · Anexo D) | `$6.942.600` | `$9.831.550` |
| **PRECIO TOTAL DE VENTA CON IVA (OFERTA COMERCIAL)** | **`$43.482.600 COP`** | **`$61.576.550 COP`** |

- **Comparación con el Tope de la Variante B (`$70.000.000 COP`):** La oferta del primer año utiliza el **`62,12 %`** del techo presupuestal, dejando una holgura de **`$26.517.400 COP`**.

---

## 9. Matriz de Riesgos y Cálculo de Contingencia (Anexo B)

Se identifican **6 riesgos técnicos, operativos y de negocio** cuantificados mediante **Valor Monetario Esperado (`EMV = Probabilidad × Impacto`)**. La suma exacta de los 6 valores esperados (**`$2.040.000 COP`** = **`7,50 %`** sobre el subtotal de `$27.192.000 COP`, dentro del rango recomendado de `5 %–15 %`) alimenta directamente por fórmula la reserva de contingencia del libro `02-B2-presupuesto-coffeecol.xlsx`:

| N.º | Riesgo Identificado | Causa Raíz | Prob. (%) | Impacto (COP) | Valor Esperado (COP) | Estrategia de Respuesta y Plan de Acción | Responsable |
|---|---|---|---:|---:|---:|---|---|
| **R1** | Cambio de alcance o reglas de fidelización durante los sprints | Requisitos comerciales volátiles de la contraparte | 15 % | `$4.000.000` | **`$600.000`** | **Mitigar:** Congelación de alcance por sprint, control formal de cambios y validación temprana en demos quincenales. | Líder Técnico (`@Juxnmp`) |
| **R2** | Caída temporal o modificación de cuotas en Google Firebase Auth | Dependencia externa de servicio SaaS | 10 % | `$5.000.000` | **`$500.000`** | **Mitigar:** Implementar degradación controlada (`RNF-014`) manteniendo catálogo/carrito activos y desacoplar proveedor tras interfaz de autenticación. | Backend Senior |
| **R3** | Retraso en entrega de fotografías, reseñas y catálogo definitivo | Disponibilidad parcial de la contraparte | 20 % | `$1.500.000` | **`$300.000`** | **Mitigar:** Solicitar insumos en la Semana 1, usar catálogo semilla de 25 cafés ya estructurado y documentar dependencia en cronograma. | Product Owner / Frontend |
| **R4** | Indisponibilidad prolongada del VPS o falla de almacenamiento | Falla de infraestructura física en nube IaaS | 10 % | `$2.000.000` | **`$200.000`** | **Transferir:** Contratar Akamai/Linode con SLA 99,99 % + backups diarios fuera de nodo y ejecutar simulacro mensual de restauración en `≤ 30 min`. | DevOps / Infraestructura |
| **R5** | Vulnerabilidad crítica o ruptura de compatibilidad en `kreait/firebase-php` (5.26 → 7.x) | Evolución de dependencias Composer sobre PHP 8.5 | 15 % | `$1.600.000` | **`$240.000`** | **Mitigar:** Auditoría mensual con `composer audit`, actualización planificada a rama 7.x y reserva de 12 h de mantenimiento preventivo. | Backend Senior |
| **R6** | Ausencia temporal por incapacidad o rotación de un integrante | Equipo compacto de 3 personas | 20 % | `$1.000.000` | **`$200.000`** | **Aceptar / Mitigar:** Revisión cruzada de código en GitHub, documentación técnica completa (`G1`/`G2`) y conocimiento compartido en repositorio. | Líder Técnico (`@Juxnmp`) |
| | **TOTAL RESERVA DE CONTINGENCIA AÑO 1 (100 % EMV CUBIERTO)** | | | | **`$2.040.000 COP`** | **Equivalente al `7,50 %` del subtotal de costos (`$27.192.000`)** | |

---

## 10. Garantías, Soporte Técnico y Niveles de Servicio (ANS)

- **Garantía Correctiva:** Se otorga una garantía de **6 meses calendario** a partir de la firma del acta de paso a producción, cubriendo sin costo adicional la corrección de cualquier defecto funcional imputable al código fuente frente a los 54 RF y 22 RNF del SRS.
- **Soporte Preventivo y Operativo:** Durante el Año 1 se incluye una bolsa mensual de **8 horas técnicas** (`$320.000 COP/mes` en `B2-09`) para actualizaciones de seguridad de Ubuntu 24.04 LTS / PHP 8.5 / MariaDB 11.4 LTS, atención de incidentes y ejecución del simulacro mensual de restauración de copias de seguridad.
- **Compromisos ANS Verificables (detalle completo en [`06-B6-contrato-terminos-referencia-ans.md`](./06-B6-contrato-terminos-referencia-ans.md)):**
  - **Disponibilidad mensual:** `≥ 99,5 %` (máximo 216 minutos/mes de caída no programada), medida 24/7 por sonda sintética externa cada 5 minutos.
  - **Tiempo de respuesta del catálogo:** `≤ 3,0 s` en percentil 95 con 30 usuarios concurrentes.
  - **Continuidad ante desastres:** `RPO ≤ 24 horas` y `RTO ≤ 30 minutos`.
  - **Primera respuesta ante incidentes críticos (Sev. 1):** `≤ 4 horas` en horario operativo.

---

## 11. Condiciones Comerciales, Propiedad Intelectual y Protección de Datos

1. **Esquema de Pagos por Hitos Verificables (Sobre `$43.482.600 COP` IVA incluido):**
   - **Hito 1 — Anticipo (50 % = `$21.741.300 COP`):** A la firma del contrato y acta de inicio para adquisición de los 2 equipos Lenovo, aprovisionamiento del VPS Akamai/Linode e inicio de ingeniería.
   - **Hito 2 — Avance Funcional Core (25 % = `$10.870.650 COP`):** Contra entrega verificada en ambiente de pruebas del catálogo, carrito, checkout atómico y autenticación híbrida (Día hábil 30).
   - **Hito 3 — Entrega Final y Producción (25 % = `$10.870.650 COP`):** Contra firma del acta de aceptación definitiva, paso a producción, entrega de código fuente y capacitación de las 2 sedes (Día hábil 47).
2. **Propiedad Intelectual (Ley 23 de 1982 y Decisión Andina 351 de 1993):** Al completarse el pago del Hito 3, el contratista cede formalmente al contratante (*Tantico Café*) los **derechos patrimoniales** de explotación sobre el software a medida desarrollado. Los autores conservan sus **derechos morales irrenunciables** (Art. 30 Ley 23/1982). Los componentes de terceros (`composer.json` y pila LAMP) se rigen por sus licencias abiertas originales (`MIT`, `BSD-3-Clause`, `Apache 2.0`, `GPLv2`, `LGPLv2.1`).
3. **Confidencialidad y Protección de Datos Personales (Ley 1581 de 2012 y Decreto 1074 de 2015):** Ambas partes suscriben deber de reserva sobre información comercial y bases de clientes. *Tantico Café* actúa como Responsable del Tratamiento y el sistema implementa autorización explícita del titular, cifrado TLS 1.3 y borrado en cascada ante solicitud de supresión.
4. **Terminación y Gestión de Cambios:** Cualquier solicitud fuera del alcance de la Sección 3 requerirá orden de cambio escrita con impacto en costo y cronograma. El contrato podrá terminarse por mutuo acuerdo o incumplimiento grave no subsanado en 15 días hábiles.

---

## 12. Vigencia de la Oferta y Anexos

- **Vigencia:** Esta propuesta técnica y económica tiene validez de **30 días calendario** contados desde el `2026-12-03` (hasta el `2027-01-02`).
- **Anexos que integran la presente propuesta:**
  - **Anexo 1 (`G3-P1`):** Formato de 14 campos, 4 Fichas Técnicas, 5 Referentes Normativos, Dimensionamiento de Licencias, Capacidad Técnica y Libro `05-A6-estimacion-economica-coffeecol.xlsx`.
  - **Anexo 2 (`B1`):** Comparativo de Proveedores con evidencia pública y TCO a 36 meses (`01-B1-comparativo-proveedores.xlsx` y `.md`).
  - **Anexo 3 (`B2`):** Presupuesto Integral de Software y Hardware con fórmulas vivas y flujo a 36 meses (`02-B2-presupuesto-coffeecol.xlsx` y `.md`).
  - **Anexo 4 (`B6`):** Lista de Verificación Contractual (14 ítems), Matriz de Cumplimiento TDR (8 requisitos) y Acuerdo de Nivel de Servicio ANS (`06-B6-contrato-terminos-referencia-ans.md`).
  - **Anexo 5 (`G1` y `G2`):** Artefactos previos del proyecto (SRS IEEE 830, Diagramas UML, Modelo Lógico 3FN y Script SQL MariaDB/InnoDB ejecutado sin errores).
