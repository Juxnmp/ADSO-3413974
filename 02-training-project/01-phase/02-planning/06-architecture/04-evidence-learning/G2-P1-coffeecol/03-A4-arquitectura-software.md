# A4 · Arquitectura del Software y Decisiones frente a RNF · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593103 · Criterio 4 (Peso 15)**

---

## 1. Definición del Estilo Arquitectónico y Comunicación entre Capas

El sistema **CoffeeCol / Tantico Café** implementa una **Arquitectura en Tres Capas Estrictas (*3-Tier Layered Architecture*) con API RESTful sin estado (*stateless*)**:

1. **Capa 1 · Presentación (*Client Tier* — HTML5, CSS3, Bootstrap 5.3, JavaScript ES6+, Chart.js v4):**
   - Responsable exclusivamente de la interfaz de usuario responsiva (`index.php`, `servicios.php`, `perfilu.php`, `dashboard.php`), el mapa vectorial SVG del Huila y la gestión local del carrito en `localStorage`.
   - **Regla estricta de capas (sin salto de capa):** La Capa de Presentación **jamás** se conecta directamente a MariaDB ni contiene consultas SQL; toda operación se realiza invocando la Capa de Lógica de Negocio mediante peticiones asíncronas `fetch()` sobre HTTP/HTTPS con cargas útiles en formato **JSON**.
2. **Capa 2 · Lógica de Negocio y Servicios API REST (*Application / Business Tier* — PHP 8.5 POO):**
   - Expone los controladores REST (`api/products.php`, `api/orders.php`, `api/recompensas.php`, `api/reports.php`, `api/perfil.php`, `api/direcciones.php`, `api/favoritos.php`, `api/announcements.php`), el middleware de seguridad (`includes/auth_middleware.php`, `includes/auth_helper.php`) y las clases de dominio/fachada (`CheckoutFacade`, `ServicioFidelizacion`, `IEstrategiaEnvio`).
   - Se comunica hacia abajo con la Capa de Datos mediante el conector `PDO` (`ConexionPdo` en `TCP 3306`) y con el proveedor externo Google Firebase Auth mediante `HTTPS 443` para validar certificados de tokens OAuth 2.0.
3. **Capa 3 · Persistencia y Datos (*Data Tier* — MariaDB 10.4 InnoDB):**
   - Aloja el esquema relacional `coffeecol` en 3FN con motor transaccional `InnoDB`, llaves foráneas y restricciones de dominio `CHECK`. Solo acepta conexiones locales autenticadas provenientes de la Capa de Lógica de Negocio.

```mermaid
flowchart TB
    subgraph Capa1 [CAPA 1: PRESENTACIÓN - Navegador Cliente]
        UI_PUB[Vistas Tienda Pública y Mapa SVG Huila
HTML5 + Bootstrap 5.3 + JS ES6+]
        UI_PER[Panel Perfil Cliente y Club Puntos
perfilu.php + localStorage]
        UI_ADM[Dashboard Administrativo SPA
dashboard.php + Chart.js v4]
    end

    subgraph Capa2 [CAPA 2: LÓGICA DE NEGOCIO Y SERVICIOS API REST - PHP 8.5]
        MW[Middleware de Autenticación y Autorización
Verificador JWT HS256 + Firebase ID Token + Rate Limiter]
        FAC[Fachada y Servicios de Dominio
CheckoutFacade + ServicioFidelizacion + IEstrategiaEnvio]
        API[Controladores REST JSON
products / orders / recompensas / reports / perfil]
        DAO[Capa de Acceso a Datos Unificada
ConexionPdo Singleton - Sentencias Preparadas PDO]
    end

    subgraph Capa3 [CAPA 3: PERSISTENCIA - Motor Relacional]
        DB[(MariaDB 10.4 InnoDB
Esquema coffeecol en 3FN - Transacciones ACID)]
    end

    subgraph Ext [SERVICIO EXTERNO DE IDENTIDAD]
        FB((Google Firebase Auth
Certificados OAuth 2.0))
    end

    UI_PUB -- "Peticiones HTTP/HTTPS REST (JSON)" --> MW
    UI_PER -- "HTTP/HTTPS + Cookie fb_token" --> MW
    UI_ADM -- "HTTP/HTTPS + Bearer JWT HS256" --> MW
    MW -- "Verifica firma OAuth (HTTPS 443)" --> FB
    MW --> API --> FAC --> DAO
    DAO -- "Protocolo MySQL TCP 3306 (Solo desde Capa 2)" --> DB
```

---

## 2. Tabla de Decisiones Arquitectónicas frente a los RNF y Alternativas Descartadas

| ID RNF (Métrica) | Decisión arquitectónica adoptada | Alternativa descartada | Razón técnica del descarte |
|---|---|---|---|
| **RNF-001** (Carga del catálogo ≤ 3,0 s) | Índices B-Tree sobre `producto(id_categoria)` y `categoria_producto(slug)`, carga diferida (`loading="lazy"`) de imágenes de café y respuesta JSON ligera desde `api/products.php` con renderizado asíncrono. | Renderizar todas las tarjetas del catálogo de forma síncrona bloqueante desde el servidor con imágenes crudas sin indexar la columna de categoría. | Provoca escaneo completo de tabla (*Full Table Scan*) y bloquea el hilo principal del navegador superando los 4,5 segundos en conexiones móviles. |
| **RNF-004** y **RNF-010** (Verificación de firma JWT HS256 con expiración de 1 h en endpoints sensibles) | Middleware centralizado (`auth_middleware.php` + `auth_helper.php`) que intercepta la cabecera `Authorization: Bearer <token>`, verifica la firma criptográfica HMAC-SHA256 con `firebase/php-jwt` y valida `exp` antes de ejecutar cualquier controlador administrativo. | Confiar en variables ocultas del formulario HTML o decodificar el payload Base64 del JWT sin validar su firma criptográfica. | Un atacante podría falsificar el payload JSON (`{"sub":"admin"}`) en el cliente y escalar privilegios sin conocer el `JWT_SECRET`. |
| **RNF-005** (Contraseñas de administrador con hash seguro y bloqueo de fuerza bruta `RF-026`) | Almacenamiento de credenciales con algoritmo `bcrypt` (`$2y$10$...`, factor de costo 10 con sal aleatoria integrada) verificado con `password_verify()`, combinado con un limitador de tasa (*Rate Limiter*) por IP de máximo 5 intentos cada 15 minutos (HTTP 429). | Cifrado simétrico reversible (AES) o hashes rápidos sin sal (`MD5` / `SHA-1`) sin control de intentos de login. | `MD5`/`SHA-1` son vulnerables a tablas arcoíris (*rainbow tables*) en segundos, y sin *rate limiting* el endpoint de login queda expuesto a ataques de diccionario por fuerza bruta. |
| **RNF-006** (Recálculo obligatorio del total del pedido en el servidor) | En `CheckoutFacade` (`api/orders.php`), el servidor consulta los precios reales vigentes en la tabla `producto` para cada `id_producto` recibido, recalcula el subtotal, aplica polimórficamente `IEstrategiaEnvio` ($12.000 o $0 si > $150.000 COP) y calcula los puntos (`floor(total/1000)`). | Insertar directamente en la tabla `pedidos` el campo `total` o `precio_unitario` enviado en el JSON desde `localStorage` del navegador. | Un usuario malintencionado puede modificar `localStorage` desde las herramientas de desarrollador del navegador y enviar un pedido de café Geisha por `$1 COP`. |
| **RNF-009** (Gestión de credenciales mediante variables de entorno `.env`) | Uso de `vlucas/phpdotenv` para cargar `DB_HOST`, `DB_USER`, `DB_PASS`, `DB_NAME` y `JWT_SECRET` desde el archivo `.env` excluido en `.gitignore`, prohibiendo credenciales quemadas en el código fuente. | Dejar las contraseñas de base de datos y la llave secreta del JWT hardcodeadas dentro de `config.php` o `auth.php` en el repositorio público de GitHub. | Expondría las llaves criptográficas en el historial público de Git, permitiendo comprometer la base de datos y firmar tokens administrativos falsos. |
| **RNF-015** y **RNF-016** (Operaciones críticas atómicas ACID y driver único PDO) | Instancia única `ConexionPdo` (*Singleton*) configurada con `PDO::ERRMODE_EXCEPTION` y `ATTR_EMULATE_PREPARES = false`, envolviendo la creación de `pedido`, `pedido_item`, suma de `puntos` e inserción en `puntos_historial` dentro de un bloque `beginTransaction()` / `commit()` / `rollBack()`. | Ejecutar múltiples sentencias `mysqli_query()` independientes en modo *autocommit* sin bloque transaccional. | Si ocurre un error en el tercer ítem del pedido o al acreditar los puntos, quedarían pedidos huérfanos sin ítems o saldos de puntos descuadrados en la base de datos. |
| **(Estilo global)** Arquitectura en 3 capas estrictas con API REST | Separación física y lógica entre vistas cliente, controladores/servicios REST en PHP 8.5 y motor MariaDB InnoDB, sin saltos de capa. | Monolito acoplado donde los archivos HTML/vistas ejecutan `SELECT/INSERT` de SQL directamente mezclados con etiquetas visuales. | Mezcla responsabilidades (viola SRP), impide reutilizar la API desde futuros clientes móviles y expone la lógica de datos en la capa visual. |
