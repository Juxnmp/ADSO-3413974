# Matriz Requisito → Caso de Uso y Distinción RF / RNF · CoffeeCol / Tantico Café

Este artefacto documenta la interpretación del informe de requisitos (SRS de **CoffeeCol / Tantico Café** elaborado bajo la norma IEEE 830-1998) para modelar las funciones del software (criterio C3 · RAP 592373).

- **Total de Requisitos Funcionales (RF) en el SRS:** 54 (`RF-001` a `RF-054`).
- **Requisitos Funcionales cubiertos por Casos de Uso:** **54 de 54 RF (100 % de cobertura**, superando el mínimo exigible del 90 % y sin ningún requisito huérfano).
- **Integración de requisitos de interacción de vista (`RF-001`, `RF-009`, `RF-010`):** Integrados explícitamente como pasos del flujo de experiencia del visitante dentro de **`CU-02 (Explorar y filtrar catálogo de productos)`** y documentados en la sección 3 por qué no se fragmentan en casos de uso atómicos separados.
- **Total de Requisitos No Funcionales (RNF) diferenciados:** 22 (`RNF-001` a `RNF-022`), clasificados en la sección 4 para demostrar la distinción estricta entre funciones del negocio (RF) y atributos de calidad o restricciones técnicas (RNF).

---

## 1. Catálogo de los 12 Casos de Uso del Sistema (Verbo + Objeto)

Siguiendo la regla de arbitraje 1 de `Rubricas_G1.md` (los CRUD se agrupan en un objetivo de negocio salvo que una operación tenga flujo, actor o reglas propias), el sistema se modela mediante **12 casos de uso**:

| ID CU | Nombre del Caso de Uso (Verbo + Objeto) | Actor Primario (Iniciador) | Actor Secundario | Tipo de Caso de Uso |
|---|---|---|---|---|
| **CU-01** | Autenticar usuario cliente | Visitante | Servicio Firebase Auth | Primario y reusable (`<<include>>`) |
| **CU-02** | Explorar y filtrar catálogo de productos | Visitante (y Cliente Registrado por herencia) | — | Primario |
| **CU-03** | Realizar checkout de pedido | Cliente Registrado | — | Primario (caso base) |
| **CU-04** | Gestionar carrito de compras | Visitante (y Cliente Registrado por herencia) | — | Primario (caso base) |
| **CU-05** | Canjear recompensa de fidelización | Cliente Registrado | — | Primario (caso base) |
| **CU-06** | Consultar perfil, historial y puntos | Cliente Registrado | — | Primario (caso base) |
| **CU-07** | Gestionar direcciones y productos favoritos | Cliente Registrado | — | Primario |
| **CU-08** | Enviar solicitud de contacto comercial | Visitante | — | Primario |
| **CU-09** | Autenticar administrador del sistema | Administrador | — | Primario y reusable (`<<include>>`) |
| **CU-10** | Gestionar catálogo de productos y anuncios | Administrador | — | Primario |
| **CU-11** | Gestionar estado de pedidos y clientes | Administrador | — | Primario |
| **CU-12** | Consultar y exportar reportes analíticos | Administrador | — | Primario |
| **CU-13** *(Incluido)* | Verificar sesión y recalcular total de orden | *(Iniciado por CU-03 mediante `<<include>>`)* | — | Subfunción obligatoria (`<<include>>`) |
| **CU-14** *(Extensión)* | Reclamar bono anual de cumpleaños | Cliente Registrado *(extiende a CU-06 mediante `<<extend>>`)* | — | Flujo condicional (`<<extend>>`) |
| **CU-15** *(Extensión)* | Aplicar cupón de recompensa en pedido | Cliente Registrado *(extiende a CU-03 mediante `<<extend>>`)* | — | Flujo condicional (`<<extend>>`) |

---

## 2. Matriz de Trazabilidad Requisito Funcional → Caso de Uso (54 RF)

| ID RF | Módulo SRS | Descripción del Requisito Funcional (SRS CoffeeCol) | Prioridad | Caso(s) de Uso que lo atienden | Estado de cobertura |
|---|---|---|---|---|---|
| **RF-001** | Presentación | Mostrar pantalla de bienvenida animada (`intro.php`) con transición automática a los 3 s. | Baja | **CU-02** Explorar y filtrar catálogo de productos *(paso inicial de entrada a la vitrina; ver sección 3)* | Cubierto (100 %) |
| **RF-002** | Presentación | Presentar mapa interactivo SVG del Huila con los 37 municipios y datos cafeteros. | Media | **CU-02** Explorar y filtrar catálogo de productos | Cubierto |
| **RF-003** | Presentación | Mostrar secciones informativas sobre beneficios del café y propósito de la marca. | Baja | **CU-02** Explorar y filtrar catálogo de productos | Cubierto |
| **RF-004** | Presentación | Presentar carrusel de alianzas o *partners* de la marca. | Baja | **CU-02** Explorar y filtrar catálogo de productos | Cubierto |
| **RF-005** | Presentación | Mostrar modal promocional de anuncio/evento activo una vez por sesión (`announcements.php`). | Baja | **CU-02** Explorar y filtrar catálogo / **CU-10** Gestionar catálogo y anuncios | Cubierto |
| **RF-006** | Catálogo | Listar los productos disponibles organizados en 5 categorías (tueste claro, medio, oscuro, cápsulas y origen especial). | Alta | **CU-02** Explorar y filtrar catálogo de productos | Cubierto |
| **RF-007** | Catálogo | Permitir filtrar el catálogo por categoría de producto. | Alta | **CU-02** Explorar y filtrar catálogo de productos | Cubierto |
| **RF-008** | Catálogo | Mostrar en cada tarjeta de producto: imagen, nombre, categoría, calificación, precio actual y precio anterior con descuento. | Alta | **CU-02** Explorar y filtrar catálogo de productos | Cubierto |
| **RF-009** | Catálogo | Aplicar animaciones de aparición progresiva (*scroll*) mediante `IntersectionObserver`. | Baja | **CU-02** Explorar y filtrar catálogo de productos *(comportamiento durante la exploración; ver sección 3)* | Cubierto (100 %) |
| **RF-010** | Catálogo | Mostrar estado de carga tipo *skeleton* mientras se obtienen productos desde la API. | Baja | **CU-02** Explorar y filtrar catálogo de productos *(retroalimentación de consulta al catálogo; ver sección 3)* | Cubierto (100 %) |
| **RF-011** | Carrito | Permitir agregar productos al carrito de compras desde el catálogo. | Alta | **CU-04** Gestionar carrito de compras | Cubierto |
| **RF-012** | Carrito | Permitir modificar la cantidad o eliminar productos del carrito. | Alta | **CU-04** Gestionar carrito de compras | Cubierto |
| **RF-013** | Carrito | Persistir el contenido del carrito en `localStorage` entre sesiones de navegación. | Media | **CU-04** Gestionar carrito de compras | Cubierto |
| **RF-014** | Carrito | Calcular automáticamente subtotal, costo de envío ($12.000 COP o gratis > $150.000 COP) y total. | Alta | **CU-04** Gestionar carrito / **CU-13** Verificar sesión y recalcular total | Cubierto |
| **RF-015** | Carrito | Mostrar un botón flotante (FAB) con el número de artículos en el carrito. | Baja | **CU-04** Gestionar carrito de compras | Cubierto |
| **RF-016** | Carrito | Validar y remover del carrito los ítems huérfanos (productos eliminados del catálogo). | Media | **CU-04** Gestionar carrito de compras | Cubierto |
| **RF-017** | Checkout | Presentar formulario de checkout que capture nombre, apellido, correo, teléfono, ciudad y dirección. | Alta | **CU-03** Realizar checkout de pedido | Cubierto |
| **RF-018** | Checkout | Validar formato de correo electrónico, teléfono y longitud mínima de campos en el checkout. | Alta | **CU-03** Realizar checkout de pedido | Cubierto |
| **RF-019** | Checkout | Mostrar resumen del pedido antes de la confirmación final (incluyendo cupón si aplica). | Alta | **CU-03** Realizar checkout / **CU-15** Aplicar cupón de recompensa | Cubierto |
| **RF-020** | Checkout | Registrar el pedido en `orders.php` y generar número de pedido único (`TAN-YYYYMMDD-NNNN`). | Alta | **CU-03** Realizar checkout / **CU-13** Verificar sesión y recalcular total | Cubierto |
| **RF-021** | Checkout | Mostrar confirmación visual de éxito con puntos ganados al completar el pedido. | Media | **CU-03** Realizar checkout de pedido | Cubierto |
| **RF-022** | Checkout | Gestionar el estado del pedido en el ciclo: `pendiente → procesando → enviado → entregado` o `cancelado`. | Alta | **CU-11** Gestionar estado de pedidos y clientes | Cubierto |
| **RF-023** | Autenticación | Permitir inicio de sesión de clientes mediante Google Sign-In a través de Firebase Authentication. | Alta | **CU-01** Autenticar usuario cliente | Cubierto |
| **RF-024** | Autenticación | Permitir inicio de sesión de clientes mediante enlace mágico (*Magic Link*) por correo electrónico. | Alta | **CU-01** Autenticar usuario cliente | Cubierto |
| **RF-025** | Autenticación | Permitir a los administradores iniciar sesión con usuario y contraseña, emitiendo token JWT HS256 (1 h). | Alta | **CU-09** Autenticar administrador del sistema | Cubierto |
| **RF-026** | Autenticación | Aplicar límite de intentos de inicio de sesión para administradores (5 intentos cada 15 minutos). | Alta | **CU-09** Autenticar administrador del sistema | Cubierto |
| **RF-027** | Autenticación | Registrar o actualizar (*upsert*) al usuario autenticado por Firebase en MySQL (`guardar_usuario.php`). | Alta | **CU-01** Autenticar usuario cliente | Cubierto |
| **RF-028** | Autenticación | Verificar el rol del usuario autenticado y redirigirlo a la vista de cliente o administrador. | Alta | **CU-01** Autenticar usuario cliente / **CU-09** Autenticar administrador | Cubierto |
| **RF-029** | Autenticación | Permitir cerrar sesión invalidando sesión de Firebase, cookie `fb_token` y sesión PHP. | Media | **CU-01** Autenticar usuario cliente / **CU-09** Autenticar administrador | Cubierto |
| **RF-030** | Perfil | Mostrar panel de perfil con avatar, nombre, correo, fecha de registro y nivel de fidelización. | Alta | **CU-06** Consultar perfil, historial y puntos | Cubierto |
| **RF-031** | Perfil | Mostrar estadísticas resumidas del usuario: puntos, número de pedidos, favoritos y direcciones. | Media | **CU-06** Consultar perfil, historial y puntos | Cubierto |
| **RF-032** | Perfil | Mostrar el historial de pedidos del usuario junto con su detalle y estado actual. | Alta | **CU-06** Consultar perfil, historial y puntos | Cubierto |
| **RF-033** | Perfil | Permitir agregar, editar, marcar como principal y eliminar direcciones guardadas (`direcciones.php`). | Media | **CU-07** Gestionar direcciones y productos favoritos | Cubierto |
| **RF-034** | Perfil | Permitir al usuario configurar su fecha de nacimiento para habilitar el bono anual de cumpleaños. | Baja | **CU-06** Consultar perfil / **CU-14** Reclamar bono anual de cumpleaños | Cubierto |
| **RF-035** | Favoritos | Permitir marcar o desmarcar un producto como favorito con actualización en interfaz. | Media | **CU-07** Gestionar direcciones y productos favoritos | Cubierto |
| **RF-036** | Favoritos | Persistir los favoritos del usuario en la tabla `usuario_favoritos` exigiendo sesión activa. | Media | **CU-07** Gestionar direcciones y productos favoritos | Cubierto |
| **RF-037** | Favoritos | Mostrar los productos favoritos tanto en el catálogo como en la vista de perfil del usuario. | Baja | **CU-06** Consultar perfil / **CU-07** Gestionar direcciones y favoritos | Cubierto |
| **RF-038** | Fidelización | Asignar puntos por compra (1 pto / $1.000 COP) y clasificar en nivel Espresso (<500), Plata (500–999) u Oro (>=1000). | Alta | **CU-03** Realizar checkout / **CU-06** Consultar perfil, historial y puntos | Cubierto |
| **RF-039** | Fidelización | Otorgar un bono de 100 puntos por cumpleaños una única vez por año calendario (`puntos_cumple_otorgados`). | Media | **CU-14** Reclamar bono anual de cumpleaños (`<<extend>>` de CU-06) | Cubierto |
| **RF-040** | Fidelización | Mantener y consultar un historial de movimientos de puntos (`puntos_historial`: acumulación y canje). | Media | **CU-06** Consultar perfil / **CU-05** Canjear recompensa de fidelización | Cubierto |
| **RF-041** | Fidelización | Permitir el canje de recompensas: 10 % descuento (300 pts), café gratis (500 pts) y kit premium (1000 pts) (`recompensas.php`). | Media | **CU-05** Canjear recompensa de fidelización | Cubierto |
| **RF-042** | Fidelización | Mostrar barra de progreso hacia el siguiente nivel de fidelización en el perfil. | Baja | **CU-06** Consultar perfil, historial y puntos | Cubierto |
| **RF-043** | Contacto | Presentar formulario de contacto con nombre, empresa, teléfono, correo y comentarios para caficultores/clientes. | Media | **CU-08** Enviar solicitud de contacto comercial | Cubierto |
| **RF-044** | Contacto | Almacenar los mensajes de contacto recibidos en la tabla `contactos` de la base de datos. | Media | **CU-08** Enviar solicitud de contacto comercial | Cubierto |
| **RF-045** | Administración | Permitir al administrador crear y actualizar productos incluyendo carga de imagen (`products.php`). | Alta | **CU-10** Gestionar catálogo de productos y anuncios | Cubierto |
| **RF-046** | Administración | Permitir al administrador eliminar productos existentes y su imagen asociada. | Alta | **CU-10** Gestionar catálogo de productos y anuncios | Cubierto |
| **RF-047** | Administración | Permitir al administrador listar, filtrar y buscar productos, así como gestionar anuncios promocionales (`announcements.php`). | Media | **CU-10** Gestionar catálogo de productos y anuncios | Cubierto |
| **RF-048** | Administración | Permitir al administrador listar pedidos, ver el detalle de ítems en ventana modal y filtrar por estado. | Alta | **CU-11** Gestionar estado de pedidos y clientes | Cubierto |
| **RF-049** | Administración | Permitir al administrador actualizar el estado de un pedido (`PATCH orders.php`) y consultar métricas. | Alta | **CU-11** Gestionar estado de pedidos y clientes | Cubierto |
| **RF-050** | Administración | Permitir al administrador consultar la base de clientes (`clientes.php`) y su historial de puntos. | Media | **CU-11** Gestionar estado de pedidos y clientes | Cubierto |
| **RF-051** | Administración | Calcular y mostrar KPIs de negocio: ventas del día, ventas del mes, pedidos del día, ticket promedio y producto top (`reports.php`). | Alta | **CU-12** Consultar y exportar reportes analíticos | Cubierto |
| **RF-052** | Administración | Presentar 4 gráficos estadísticos con Chart.js: ventas diarias, productos top, ventas por categoría y tendencia mensual. | Media | **CU-12** Consultar y exportar reportes analíticos | Cubierto |
| **RF-053** | Administración | Permitir filtrar los reportes por rango de fechas (hoy, 7 días, 30 días, mes, año o personalizado). | Media | **CU-12** Consultar y exportar reportes analíticos | Cubierto |
| **RF-054** | Administración | Permitir exportar los reportes analíticos en formato CSV (compatible con Excel) y en PDF. | Media | **CU-12** Consultar y exportar reportes analíticos | Cubierto |

---

## 3. Justificación de los 3 Requisitos del SRS no modelados como Casos de Uso independientes

De acuerdo con los principios de UML 2.5 y el criterio C3 de `Rubricas_G1.md`, un Caso de Uso representa un **objetivo con valor de negocio iniciado por un actor**. Los siguientes 3 requisitos (5,6 % del total) no constituyen casos de uso porque son detalles de presentación visual o retroalimentación de interfaz ya contenidos dentro de la navegación del catálogo (`CU-02`):

1. **`RF-001` (Pantalla de bienvenida animada `intro.php` con redirección tras 3 segundos):** Es una transición estética automática al cargar la raíz del sitio antes de mostrar la *landing page*; el visitante no tiene como objetivo de negocio «ver una animación de 3 segundos».
2. **`RF-009` (Animaciones de aparición progresiva en *scroll* con `IntersectionObserver`):** Es un efecto visual de CSS/JavaScript durante la ejecución de `CU-02 (Explorar y filtrar catálogo de productos)`.
3. **`RF-010` (Estado de carga tipo *skeleton* mientras responde la API de productos):** Es un mecanismo técnico de retroalimentación visual de usabilidad (directamente ligado a `RNF-012`), ejecutado internamente durante la carga asíncrona de `CU-02`.

---

## 4. Distinción frente a los Requisitos No Funcionales (RNF-001 a RNF-022)

Para evitar confundir funciones del sistema (RF) con restricciones de diseño o atributos de calidad (RNF), la siguiente tabla resume cómo los **22 Requisitos No Funcionales** del SRS condicionan transversalmente los casos de uso sin ser casos de uso por sí mismos:

| Categoría ISO/IEC 25010 | IDs en el SRS | Descripción sintética de la restricción o métrica de calidad | Casos de uso sobre los que aplica transversalmente |
|---|---|---|---|
| **Rendimiento** | `RNF-001` a `RNF-003` | Carga del catálogo ≤ 3 s (`RNF-001`); operaciones del carrito < 500 ms (`RNF-002`); renderizado de reportes Chart.js < 5 s con 1 año de datos (`RNF-003`). | `CU-02`, `CU-04`, `CU-12` |
| **Seguridad** | `RNF-004` a `RNF-010` | Verificación obligatoria de firma JWT HS256 (`RNF-004`, expiración 1 h `RNF-010`); contraseñas de admin con hash `bcrypt` (`RNF-005`); **recálculo obligatorio del total del pedido en el servidor** (`RNF-006`); restricción CORS (`RNF-007`); ocultamiento de trazas de error (`RNF-008`); secretos en `.env` (`RNF-009`). | `CU-01`, `CU-03`, `CU-05`, `CU-09`, `CU-10`, `CU-11`, `CU-12`, `CU-13` |
| **Usabilidad** | `RNF-011` a `RNF-013` | Diseño responsivo 360 px a 1920 px en Bootstrap 5.3 (`RNF-011`); retroalimentación visual *skeleton/spinners* (`RNF-012`); validación de formularios en cliente con mensajes en español (`RNF-013`). | Todos (`CU-01` a `CU-12`) |
| **Disponibilidad y Confiabilidad** | `RNF-014`, `RNF-015` | Manejo controlado de caída temporal de Firebase (`RNF-014`); **transacciones atómicas ACID (`beginTransaction`/`commit`/`rollBack`)** en pedidos y canje de puntos (`RNF-015`). | `CU-01`, `CU-03`, `CU-05`, `CU-13` |
| **Mantenibilidad y Portabilidad** | `RNF-016` a `RNF-020` | Unificación del driver de acceso a datos en PDO (`RNF-016`); reutilización de `header.php`/`footer.php` (`RNF-017`); modularización del dashboard (`RNF-018`); compatibilidad con Chrome, Edge, Firefox y Safari (`RNF-019`) y entre MySQL/MariaDB (`RNF-020`). | Arquitectura global del sistema (Guía 2) |
| **Legales y Normativos** | `RNF-021`, `RNF-022` | Cumplimiento de la Ley 1581 de 2012 de Protección de Datos Personales (`RNF-021`) y Ley 527 de 1999 de Comercio Electrónico (`RNF-022`). | `CU-01`, `CU-03`, `CU-08`, `CU-11` |
