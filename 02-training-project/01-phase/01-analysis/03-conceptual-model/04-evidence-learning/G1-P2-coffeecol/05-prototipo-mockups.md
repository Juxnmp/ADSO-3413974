# Prototipo Inicial del Software (Mockups Rotulados por Caso de Uso) · CoffeeCol / Tantico Café

De acuerdo con el criterio C5 (RAP 592374) de `Rubricas_G1.md`, este artefacto presenta **cuatro (4) pantallas de prototipo** (superando el mínimo exigible de 3 pantallas), reutilizando y ajustando el prototipo base del proyecto (`03-execute/14-week/02-optional-activity/CoffeeCol_Mockup.pptx` y las vistas desplegadas del portal CoffeeCol).

**Cada pantalla está explícitamente rotulada con el identificador y nombre del Caso de Uso que atiende** (cero pantallas huérfanas) y vinculada a las plantillas extendidas de `02-plantillas-casos-uso-extendidas.md`.

---

## Pantalla 1 (`M-01`) · Atiende a: **`CU-01 · Autenticar usuario cliente`** {#pantalla-1-cu-01}

- **Caso de uso atendido:** `CU-01 · Autenticar usuario cliente` (vista `includes/loginu.php`)
- **Requisitos funcionales reflejados:** `RF-023` (Google Sign-In), `RF-024` (Enlace mágico *Magic Link* por correo), `RF-027` (Sincronización de perfil) y `RNF-013` (Mensajes claros en español).
- **Elementos interactivos verificados contra la plantilla extendida `CU-01`:**
  1. Botón de autenticación federada con cuenta de Google (flujo principal, pasos 3 a 5).
  2. Campo de correo electrónico y botón «Enviar enlace mágico de acceso» (flujo alterno `3a`).
  3. Zona de alerta controlada ante cancelación o indisponibilidad temporal del proveedor de identidad (excepciones `4b` y `5b`).

```
+-------------------------------------------------------------------------------+
|  [RÓTULO DE TRAZABILIDAD: M-01 · Caso de Uso CU-01 Autenticar usuario cliente]|
+-------------------------------------------------------------------------------+
|  CoffeeCol / Tantico Café                           [Inicio] [Catálogo] [Login]|
+-------------------------------------------------------------------------------+
|                                                                               |
|                   +---------------------------------------+                   |
|                   |      Bienvenido a Tantico Café        |                   |
|                   |  Café especial del Huila a tu taza    |                   |
|                   |                                       |                   |
|                   |  [ (G) Continuar con Google (RF-023) ]| <-- Paso 3 CU-01  |
|                   |                                       |                   |
|                   |  --------- o ingresa sin clave -------|                   |
|                   |                                       |                   |
|                   |  Correo electrónico:                  |                   |
|                   |  [ cliente@correo.com              ]  |                   |
|                   |  [ Enviar Magic Link al correo     ]  | <-- Flujo 3a      |
|                   |                                       |                   |
|                   |  (!) Aviso de estado / validación     | <-- Excepción 4b  |
|                   +---------------------------------------+                   |
+-------------------------------------------------------------------------------+
```

---

## Pantalla 2 (`M-02`) · Atiende a: **`CU-02 · Explorar y filtrar catálogo de productos`** {#pantalla-2-cu-02}

- **Caso de uso atendido:** `CU-02 · Explorar y filtrar catálogo de productos` (vistas `index.php` e `includes/servicios.php`)
- **Requisitos funcionales reflejados:** `RF-002` (Mapa interactivo SVG del Huila con 37 municipios), `RF-006` (5 categorías de café), `RF-007` (Filtro por categoría), `RF-008` (Tarjeta con precio, descuento y calificación) y `RF-035` (Botón de corazón para favoritos `CU-07`).

```
+-------------------------------------------------------------------------------+
| [RÓTULO: M-02 · Caso de Uso CU-02 Explorar y filtrar catálogo de productos]   |
+-------------------------------------------------------------------------------+
| CoffeeCol / Tantico Café     [Mapa Huila] [Catálogo] [Puntos] [Carrito (2)]   |
+-------------------------------------------------------------------------------+
| SECCIÓN ORIGEN: Mapa Interactivo SVG del Huila (RF-002)                       |
|  [ (o) Neiva ]  [ (o) Garzón ]  [ (o) Pitalito ]  [ (*) San Agustín 1850m ]   |
+-------------------------------------------------------------------------------+
| FILTROS DE CATEGORÍA (RF-006, RF-007):                                        |
|  [ Todos (25) ] [Tueste Claro] [Tueste Medio] [Tueste Oscuro] [Cápsulas] [Esp]|
|  Buscar: [ Geisha / Bourbon...                                          ]     |
+-------------------------------------------------------------------------------+
|  +-----------------------+  +-----------------------+  +--------------------+ |
|  | [Imagen Café]     [♥] |  | [Imagen Café]     [♡] |  | [Imagen Café]  [♡] | |
|  | Origen Especial  ★5.0 |  | Tueste Claro     ★4.8 |  | Cápsulas      ★4.6 | |
|  | Geisha Huila Washed   |  | Aurora Claro Huila    |  | Cápsulas Intenso   | |
|  | 100 g · El Pital      |  | 250 g · Macizo        |  | Caja x 10 uds      | |
|  | $89.000 COP           |  | $42.000 COP           |  | $24.000 COP        | |
|  | [ + Agregar carrito ] |  | [ + Agregar carrito ] |  | [ + Agregar ]      | |
|  +-----------------------+  +-----------------------+  +--------------------+ |
+-------------------------------------------------------------------------------+
```

---

## Pantalla 3 (`M-03`) · Atiende a: **`CU-03 · Realizar checkout de pedido`** (y **`CU-04 · Gestionar carrito de compras`**) {#pantalla-3-cu-03}

- **Caso de uso atendido:** `CU-03 · Realizar checkout de pedido` (con inclusión `CU-13` y extensión `CU-15`)
- **Requisitos funcionales reflejados:** `RF-011` a `RF-015` (Carrito lateral y cálculo de envío: $12.000 COP o gratis > $150.000 COP), `RF-017` a `RF-021` (Formulario de entrega, validación, resumen verificado, registro atómico y puntos ganados).
- **Elementos verificados contra la plantilla extendida `CU-03`:**
  1. Selector de dirección guardada y campo opcional de cupón Tantico (flujo alterno `3a` / `CU-15`).
  2. Indicador dinámico de tarifa de envío ($12.000 COP o `GRATIS > $150.000 COP`, flujo alterno `4a`).
  3. Resumen con puntos Tantico a acreditar (`1 pto / $1.000 COP`, paso 7b).

```
+-------------------------------------------------------------------------------+
| [RÓTULO: M-03 · Caso de Uso CU-03 Realizar checkout de pedido (y CU-04)]      |
+-------------------------------------------------------------------------------+
|  DATOS DE ENTREGA DEL PEDIDO (RF-017, RF-018)   | RESUMEN VERIFICADO (RF-019) |
|  ---------------------------------------------- | --------------------------- |
|  Usar dirección guardada (Flujo 3a):            | 2x Geisha Huila     $178.000|
|  [ Casa: Calle 12 #5-34, Neiva, Huila      v ]  | 1x Cápsulas Intenso  $24.000|
|                                                 | --------------------------- |
|  Nombre *:   [ Juan Mathias ] Apellido *: [ P.] | Subtotal:          $202.000 |
|  Correo *:   [ cliente@correo.com            ]  | Envío (Flujo 4a):    GRATIS |
|  Teléfono *: [ 3154829100 ] Ciudad *: [ Neiva]  | (> $150.000 COP = $0 COP)   |
|  Dirección *:[ Calle 12 #5-34 Barrio Centro  ]  | --------------------------- |
|                                                 | Cupón Tantico (CU-15):      |
|                                                 | [ TAN-DESC10-A1B2 ] [Aplicar|
|                                                 | TOTAL A PAGAR:     $202.000 |
|                                                 | Puntos a ganar:    +202 pts |
|  [ Cancelar ]          [ Confirmar Orden (Paso 5) -> Genera TAN-20261126-0001]|
+-------------------------------------------------------------------------------+
```

---

## Pantalla 4 (`M-04`) · Atiende a: **`CU-05 · Canjear recompensa de fidelización`** (y **`CU-06 · Consultar perfil, historial y puntos`**) {#pantalla-4-cu-05}

- **Caso de uso atendido:** `CU-05 · Canjear recompensa de fidelización` y `CU-06 · Consultar perfil, historial y puntos` (con extensión `CU-14 · Reclamar bono anual de cumpleaños`, vista `includes/perfilu.php`)
- **Requisitos funcionales reflejados:** `RF-030` a `RF-032` (Perfil e historial de pedidos), `RF-038` (Nivel Espresso, Plata u Oro), `RF-039` (Bono anual de cumpleaños +100 pts), `RF-040` (Historial de movimientos de puntos), `RF-041` (Canje de recompensas de 300, 500 y 1000 puntos) y `RF-042` (Barra de progreso).

```
+-------------------------------------------------------------------------------+
| [RÓTULO: M-04 · Caso de Uso CU-05 Canjear recompensa de fidelización y CU-06] |
+-------------------------------------------------------------------------------+
| PERFIL DEL CLIENTE: @Juxnmp · Nivel Actual: PLATA (620 Puntos Acumulados)     |
| Progreso a Nivel Oro (1000 pts): [████████████████░░░░░░░░] 62% (RF-042)      |
| [ 🎂 Reclamar Bono Anual de Cumpleaños +100 pts (CU-14 · Flujo 3a · RF-039) ] |
+-------------------------------------------------------------------------------+
| CATÁLOGO DE RECOMPENSAS CANJEABLES (CU-05 · RF-041):                          |
| +------------------------+ +------------------------+ +---------------------+ |
| | Bono 10% de Descuento  | | Café de la Casa Gratis | | Kit Catador Premium | |
| | Costo: 300 Puntos      | | Costo: 500 Puntos      | | Costo: 1000 Puntos  | |
| | Estado: DESBLOQUEADO   | | Estado: DESBLOQUEADO   | | Faltan 380 puntos   | |
| | [ Canjear (300 pts) ]  | | [ Canjear (500 pts) ]  | | [ Bloqueado (4b) ]  | |
| +------------------------+ +------------------------+ +---------------------+ |
+-------------------------------------------------------------------------------+
| HISTORIAL DE MOVIMIENTOS DE PUNTOS (RF-040) Y PEDIDOS (RF-032):               |
| • 2026-11-26 | 🎁 Canje: Bono 10% Descuento (Cupón: TAN-DESC10-9F2A) | -300 pt|
| • 2026-11-25 | 🛍️ Compra Pedido #TAN-20261125-0004 (Estado: Enviado) | +202 pt|
| • 2026-11-11 | 🎂 Bono anual de cumpleaños otorgado (Año 2026)       | +100 pt|
+-------------------------------------------------------------------------------+
```
