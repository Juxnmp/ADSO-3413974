# B4 · Presentación y Guion de Negociación a la Contraparte (10 Minutos / 10 Diapositivas) · CoffeeCol / Tantico Café

**Competencia 220501094 · RAP 593061 · Criterio C4 (Peso 10)**  
**Archivo de presentación visual (10 diapositivas widescreen):** [`04-B4-presentacion-negociacion.pdf`](./04-B4-presentacion-negociacion.pdf)

---

## 1. Estrategia y Propósito de la Negociación (Declaración Previa)

| Elemento de Negociación | Definición Concreta para CoffeeCol / Tantico Café (Variante B) |
|---|---|
| **Objetivo de la reunión** | Validar el alcance técnico, el cronograma de 47 días hábiles, el ANS del 99,5 % y cerrar la aceptación de la Propuesta Técnica v1.0 por **`$43.482.600 COP` con IVA** (Año 1), recogiendo al menos 4 observaciones reales de la contraparte para la versión 1.1. |
| **Posición ideal** | Aprobación del alcance completo (54 RF + 2 equipos Lenovo para Neiva y Pitalito + VPS Akamai/Linode + 8 h/mes de soporte), forma de pago **50 % / 25 % / 25 %** por hitos, margen comercial del 20 % y garantía correctiva de 6 meses. |
| **Posición mínima aceptable** | Mantener la rentabilidad mínima del **15 % de margen** (precio piso con IVA de **`$40.924.800 COP`**) o ajustar el esquema de pagos a **40 % / 30 % / 30 %**, sin sacrificar las medidas de seguridad obligatorias (`RNF-004` a `RNF-010`), el recálculo en servidor ni la base de datos en 3FN. |
| **MAAN / BATNA** *(Mejor Alternativa a un Acuerdo Negociado)* | Si la contraparte solicita reducir el presupuesto por debajo del piso aceptable, ofrecer un **MVP Fase 1 sin adquisición de hardware ni módulo de reportes avanzados** (solo plataforma web catálogo + carrito + checkout + VPS por **`$28.500.000 COP` con IVA**), dejando hardware y analítica para una Fase 2 contratada por aparte. |

---

## 2. Guion Cronometrado de 10 Minutos (Orden Orientado al Interés del Cliente · 10 Diapositivas)

1. **Diapositiva 1 · Portada y Propósito (0:00 – 0:45):** Saludo a la contraparte (*Tantico Café*), presentación de la Propuesta Técnica v1.0 bajo la Variante B (120 usuarios, 30 concurrentes, 2 sedes Neiva y Pitalito, 99,5 % de disponibilidad).
2. **Diapositiva 2 · El Problema de Negocio (0:45 – 1:45):** Hoy los cafés especiales del Huila pierden margen frente a intermediarios, carecen de trazabilidad digital por municipio y gestionan pedidos manualmente sin programa de recompra.
3. **Diapositiva 3 · Beneficios Medibles para Tantico Café (1:45 – 2:45):** Venta directa en línea 24/7, mapa interactivo de los 37 municipios del Huila, fidelización automatizada (*Espresso/Plata/Oro* con bono de cumpleaños y canje de cupones) y control centralizado en 2 sedes con KPIs en `< 5 s`.
4. **Diapositiva 4 · Solución y Arquitectura en Producción (2:45 – 4:15):** Presentación del diagrama de despliegue ajustado (`4 nodos`): Navegadores y 2 sedes (`Lenovo IdeaPad Slim 3`) → VPS Cloud `Akamai/Linode 4 GB` (`Apache 2.4 + PHP 8.5 + MariaDB 11.4 LTS` con soporte hasta 2029, puerto `3306` privado) → `Google Firebase Auth` (`HTTPS TLS 1.3`) + Backups diarios automáticos.
5. **Diapositiva 5 · Selección Objetiva de Proveedores (4:15 – 5:15):** Resumen de `B1`: por qué ganó **Akamai/Linode** (`4,90/5`, ahorro `$316.800` a 36 m frente a DigitalOcean) y por qué ganó **Lenovo IdeaPad Slim 3** (`4,83/5`, ahorro `$388.068` frente a HP 15).
6. **Diapositiva 6 · Inversión, Transparencia de Costos y Tope (5:15 – 6:45):** Desglose de `B2`: Costo base con contingencia `$29.232.000`, Precio de venta sin IVA (margen 20 %) `$36.540.000`, IVA 19 % `$6.942.600`, **Total Año 1 con IVA: `$43.482.600 COP`** (**62,12 %** del tope de `$70.000.000`, dejando `$26,5 M` de holgura). Flujo de años 2 y 3: `$9.046.975/año` con IVA.
7. **Diapositiva 7 · Plan de Trabajo y Cronograma con Ruta Crítica (6:45 – 7:45):** Metodología Scrum + Kanban, 10 tareas en EDT, **47 días hábiles** totales y ruta crítica (`T1 → T2 → T3 → T5 → T7 → T8 → T9 → T10`) con 3 hitos verificables de pago (50 / 25 / 25).
8. **Diapositiva 8 · Gestión de Riesgos y Compromisos ANS (7:45 – 8:45):** Matriz de 6 riesgos (`EMV = $2.040.000 = 7,50 %`) y ANS medible: disponibilidad **≥ 99,5 %** (máx. 216 min/mes), carga del catálogo **≤ 3,0 s**, **RPO ≤ 24 h** y **RTO ≤ 30 min** con compensaciones contractuales claras.
9. **Diapositiva 9 · Garantías, Propiedad Intelectual y Protección de Datos (8:45 – 9:20):** Cesión patrimonial al cliente tras el pago final (Ley 23/1982), cumplimiento de Ley 1581/2012, 6 meses de garantía correctiva y vigencia de oferta de 30 días.
10. **Diapositiva 10 · Preguntas, Objeciones y Siguientes Pasos (9:20 – 10:00):** Apertura del espacio de validación para registrar mínimo 4 sugerencias/objeciones en el acta `B5` y acordar la emisión de la Propuesta v1.1 (`B7`).

---

## 3. Objeciones Anticipadas de la Contraparte y Respuestas Preparadas (4 Objeciones)

| # | Objeción Anticipada del Cliente | Respuesta Técnica y Comercial Preparada |
|---|---|---|
| **1** | *«El costo total de `$43,48 millones` con IVA se siente alto para nuestra operación inicial; ¿no podemos pagar menos usando una plantilla gratuita?»* | Una plantilla genérica no integra el mapa SVG de los 37 municipios del Huila, el motor de puntos por compra con bono anual de cumpleaños ni la base de datos en 3FN con recálculo en servidor (`RNF-006`). Además, `$43,48 M` representa solo el **62,1 %** del tope presupuestal de `$70 M`, incluye los 2 equipos portátiles de Neiva y Pitalito, todo el primer año de VPS/soporte y ahorra licencias comerciales gracias al stack Open Source (`$0` en BD y backend). Si desean bajar inversión inicial, activamos nuestra MAAN excluyendo los equipos físicos (`-$4,99 M` sin margen/IVA). |
| **2** | *«¿Qué pasa si se cae Google Firebase o el servidor VPS en un día pico de ventas? Un solo servidor es un punto único de fallo.»* | Si falla Firebase, `RNF-014` garantiza degradación controlada: el catálogo público y el carrito siguen funcionando y se informa al usuario. Frente al VPS único, contratar un clúster redundante activo-activo duplicaría el costo cloud y de administración, innecesario para 30 concurrentes; lo mitigamos con SLA del proveedor del **99,99 %**, backups diarios automáticos (`RPO ≤ 24 h`), restauración probada cada mes (`RTO ≤ 30 min`) y monitoreo externo 24/7. |
| **3** | *«¿Por qué no incluyen pagos en línea con tarjeta/PSE (Wompi o PayU) dentro de este mismo precio?»* | En el SRS del proyecto (sección 1.2) la pasarela bancaria quedó excluida de la v1.0 para evitar retrasos de certificación bancaria y comisiones variables; sin embargo, nuestra arquitectura en 3 capas (`CheckoutFacade`) ya está desacoplada para conectar una interfaz `IPasarelaPago` en una Fase 2 sin reescribir el núcleo del checkout. |
| **4** | *«¿Quién queda dueño del código fuente y qué pasa si luego queremos que otro ingeniero lo mantenga?»* | Conforme al Art. 183 de la Ley 23 de 1982, al completar el pago final se ceden los **derechos patrimoniales** del código a *Tantico Café* (conservando el equipo solo los derechos morales irrenunciables). Además, el 100 % de las librerías de `composer.json` son permisivas (`MIT` / `BSD-3-Clause`) o `LGPLv2.1` sin modificar, por lo que cualquier equipo técnico puede mantenerlo sin ataduras ni licencias ocultas. |
