# B4 · Diccionario de Datos Completo (100 % de Tablas y Columnas) · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593101 · Criterio 4 (Peso 10)**

- **Estándar de nombrado declarado:** Nombres de tablas en **singular y `snake_case`** (`usuario`, `pedido`, `pedido_item`), columnas en `snake_case`, llaves primarias con formato `id_<tabla>`, llaves foráneas con el mismo nombre de la PK referenciada (`id_usuario`, `id_categoria`, `id_pedido`, `id_producto`, `id_recompensa`) y restricciones nombradas (`fk_<table>_<ref>`, `uk_<table>_<col>`, `ck_<table>_<regla>`).
- **Consistencia 100 %:** Todos los nombres de tablas, columnas, tipos, longitudes y restricciones coinciden exactamente con el Modelo Lógico B2 y con el Script SQL ejecutable B5 (`04-B5-script-sql-coffeecol.sql`).

---

## 1. Tabla `usuario` (Clientes registrados vía Firebase Authentication)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `usuario` | `id_usuario` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Entero positivo secuencial identificador del cliente |
| `usuario` | `firebase_uid` | VARCHAR | 128 | `NOT NULL`, `UNIQUE (uk_usuario_firebase)` | UID alfanumérico emitido por Google Firebase Auth |
| `usuario` | `nombre` | VARCHAR | 100 | `NOT NULL` | Nombre completo del cliente (mínimo 2 caracteres) |
| `usuario` | `email` | VARCHAR | 150 | `NOT NULL`, `UNIQUE (uk_usuario_email)` | Correo electrónico válido con formato `usuario@dominio` |
| `usuario` | `foto_url` | VARCHAR | 500 | `NULL` | URL HTTPS del avatar de perfil del cliente |
| `usuario` | `fecha_nacimiento` | DATE | n/a | `NULL` | Fecha `YYYY-MM-DD` para validación del bono anual (`RF-034`) |
| `usuario` | `puntos` | INTEGER | 11 | `NOT NULL`, `DEFAULT 0`, `CHECK (puntos >= 0)` | Saldo acumulado de puntos Tantico (entero ≥ 0) |
| `usuario` | `anio_bono_cumple` | INTEGER | 4 | `NULL`, `CHECK (anio_bono_cumple >= 2024)` | Año calendario (`YYYY`) del último bono de cumpleaños otorgado (`RF-039`) |
| `usuario` | `fecha_registro` | TIMESTAMP | n/a | `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP` | Fecha y hora UTC de alta del cliente |

## 2. Tabla `usuario_direccion` (Libreta de direcciones de entrega del cliente)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `usuario_direccion` | `id_direccion` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único de la dirección guardada |
| `usuario_direccion` | `id_usuario` | INTEGER | 11 | `FK → usuario(id_usuario)`, `NOT NULL`, `ON DELETE CASCADE` | Cliente propietario de la dirección (`RF-033`) |
| `usuario_direccion` | `tipo` | VARCHAR | 30 | `NOT NULL`, `DEFAULT 'Casa'` | Etiqueta de ubicación (`'Casa'`, `'Oficina'`, `'Finca'`) |
| `usuario_direccion` | `direccion` | VARCHAR | 255 | `NOT NULL` | Nomenclatura vial o veredal de entrega |
| `usuario_direccion` | `ciudad` | VARCHAR | 100 | `NOT NULL`, `DEFAULT 'Neiva'` | Municipio de destino en Colombia |
| `usuario_direccion` | `departamento` | VARCHAR | 100 | `NOT NULL`, `DEFAULT 'Huila'` | Departamento de destino en Colombia |
| `usuario_direccion` | `es_principal` | INTEGER | 1 | `NOT NULL`, `DEFAULT 0`, `CHECK (es_principal IN (0, 1))` | Indicador booleano: `1` = dirección predeterminada, `0` = secundaria |

## 3. Tabla `categoria_producto` (Categorías del catálogo de café de especialidad)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `categoria_producto` | `id_categoria` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único de la categoría de café |
| `categoria_producto` | `slug` | VARCHAR | 50 | `NOT NULL`, `UNIQUE (uk_categoria_slug)` | Código URL: `'tueste-claro'`, `'tueste-medio'`, `'tueste-oscuro'`, `'capsulas'`, `'origen-especial'` (`RF-006`) |
| `categoria_producto` | `nombre` | VARCHAR | 80 | `NOT NULL` | Nombre comercial visible en filtros del catálogo |
| `categoria_producto` | `descripcion` | VARCHAR | 200 | `NOT NULL` | Descripción del perfil de tueste o presentación |

## 4. Tabla `producto` (Catálogo de cafés especiales del Huila y Colombia)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `producto` | `id_producto` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único del producto en el catálogo |
| `producto` | `id_categoria` | INTEGER | 11 | `FK → categoria_producto(id_categoria)`, `NOT NULL`, `ON DELETE RESTRICT` | Categoría a la que pertenece el café (`RF-006`) |
| `producto` | `nombre` | VARCHAR | 100 | `NOT NULL` | Nombre comercial del café o microlote |
| `producto` | `descripcion` | TEXT | n/a | `NULL` | Notas de cata SCA, origen, altitud y proceso de beneficio |
| `producto` | `precio` | DECIMAL | 10,2 | `NOT NULL`, `CHECK (precio > 0)` | Precio unitario vigente en pesos colombianos (COP > 0) |
| `producto` | `precio_antes` | DECIMAL | 10,2 | `NULL`, `CHECK (precio_antes IS NULL OR precio_antes > precio)` | Precio anterior tachado cuando existe promoción (`RF-008`) |
| `producto` | `rating_valor` | DECIMAL | 2,1 | `NOT NULL`, `DEFAULT 5.0`, `CHECK (rating_valor BETWEEN 0.0 AND 5.0)` | Calificación promedio del producto en escala de `0.0` a `5.0` |
| `producto` | `rating_cantidad` | INTEGER | 11 | `NOT NULL`, `DEFAULT 0`, `CHECK (rating_cantidad >= 0)` | Cantidad total de valoraciones recibidas (entero ≥ 0) |
| `producto` | `unidad` | VARCHAR | 50 | `NOT NULL` | Presentación comercial (`'100 g'`, `'250 g'`, `'500 g'`, `'1 kg'`, `'Caja x 10 ud'`) |
| `producto` | `badge` | VARCHAR | 50 | `NULL` | Etiqueta comercial destacada (`'Nuevo'`, `'Popular'`, `'Especial'`, `'-13%'`) |
| `producto` | `imagen_url` | VARCHAR | 255 | `NULL` | Ruta relativa o URL de la fotografía del producto (`RF-045`) |

## 5. Tabla `usuario_favorito` (Tabla intermedia N:M de favoritos / wishlist)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `usuario_favorito` | `id_favorito` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único del registro de favorito |
| `usuario_favorito` | `id_usuario` | INTEGER | 11 | `FK → usuario(id_usuario)`, `NOT NULL`, `ON DELETE CASCADE`, `UNIQUE(id_usuario, id_producto)` | Cliente que marca el producto como favorito (`RF-036`) |
| `usuario_favorito` | `id_producto` | INTEGER | 11 | `FK → producto(id_producto)`, `NOT NULL`, `ON DELETE CASCADE`, `UNIQUE(id_usuario, id_producto)` | Producto marcado en la lista de deseos |
| `usuario_favorito` | `fecha_marcado` | TIMESTAMP | n/a | `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP` | Fecha y hora en que el cliente agregó el favorito |

## 6. Tabla `pedido` (Cabecera de órdenes de compra confirmadas en el checkout)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `pedido` | `id_pedido` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador interno secuencial del pedido |
| `pedido` | `numero_pedido` | VARCHAR | 25 | `NOT NULL`, `UNIQUE (uk_pedido_numero)` | Código oficial rastreable formato `'TAN-YYYYMMDD-NNNN'` (`RF-020`) |
| `pedido` | `id_usuario` | INTEGER | 11 | `FK → usuario(id_usuario)`, `NOT NULL`, `ON DELETE RESTRICT` | Cliente titular que realizó la compra |
| `pedido` | `nombre_destinatario` | VARCHAR | 120 | `NOT NULL` | Nombre y apellido de quien recibe el pedido (`RF-017`) |
| `pedido` | `telefono_contacto` | VARCHAR | 20 | `NOT NULL` | Teléfono fijo o móvil de contacto para el transportador |
| `pedido` | `ciudad_entrega` | VARCHAR | 100 | `NOT NULL` | Ciudad o municipio de entrega del pedido |
| `pedido` | `direccion_entrega` | VARCHAR | 255 | `NOT NULL` | Dirección física exacta de entrega en el momento de la orden |
| `pedido` | `subtotal` | DECIMAL | 10,2 | `NOT NULL`, `CHECK (subtotal >= 0)` | Suma verificada de `cantidad * precio_unitario` de los ítems (`RNF-006`) |
| `pedido` | `costo_envio` | DECIMAL | 10,2 | `NOT NULL`, `CHECK (costo_envio IN (0, 12000))` | Tarifa de transporte: `$12.000 COP` o `$0 COP` si `subtotal > 150000` (`RF-014`) |
| `pedido` | `total` | DECIMAL | 10,2 | `NOT NULL`, `CHECK (total >= subtotal)` | Monto final de la orden (`subtotal + costo_envio`) en COP |
| `pedido` | `estado` | VARCHAR | 20 | `NOT NULL`, `DEFAULT 'pendiente'`, `CHECK (estado IN ('pendiente','procesando','enviado','entregado','cancelado'))` | Ciclo de vida oficial del pedido (`RF-022`, `RF-049`) |
| `pedido` | `fecha_pedido` | TIMESTAMP | n/a | `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP` | Fecha y hora exacta de confirmación del checkout |

## 7. Tabla `pedido_item` (Tabla intermedia N:M con detalle de líneas por pedido)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `pedido_item` | `id_pedido_item` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único de la línea del pedido |
| `pedido_item` | `id_pedido` | INTEGER | 11 | `FK → pedido(id_pedido)`, `NOT NULL`, `ON DELETE CASCADE`, `UNIQUE(id_pedido, id_producto)` | Pedido padre al que pertenece el ítem |
| `pedido_item` | `id_producto` | INTEGER | 11 | `FK → producto(id_producto)`, `NOT NULL`, `ON DELETE RESTRICT`, `UNIQUE(id_pedido, id_producto)` | Producto adquirido (no se permite borrar un producto con ventas históricas) |
| `pedido_item` | `cantidad` | INTEGER | 11 | `NOT NULL`, `CHECK (cantidad > 0)` | Número de unidades compradas del producto (entero ≥ 1) |
| `pedido_item` | `precio_unitario` | DECIMAL | 10,2 | `NOT NULL`, `CHECK (precio_unitario > 0)` | Precio unitario en COP vigente al momento de la compra (`RNF-006`) |

## 8. Tabla `recompensa` (Catálogo del Club de Fidelización Tantico)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `recompensa` | `id_recompensa` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único del beneficio canjeable |
| `recompensa` | `codigo` | VARCHAR | 40 | `NOT NULL`, `UNIQUE (uk_recompensa_codigo)` | Clave de negocio: `'descuento_10'`, `'cafe_gratis'`, `'kit_premium'` (`RF-041`) |
| `recompensa` | `nombre` | VARCHAR | 100 | `NOT NULL` | Nombre comercial de la recompensa |
| `recompensa` | `puntos_requeridos` | INTEGER | 11 | `NOT NULL`, `CHECK (puntos_requeridos > 0)` | Costo en puntos para desbloquear y canjear (`300`, `500`, `1000`) |
| `recompensa` | `prefijo_cupon` | VARCHAR | 20 | `NOT NULL` | Prefijo del código generado (`'TAN-DESC10'`, `'TAN-CAFE'`, `'TAN-KIT'`) |
| `recompensa` | `descripcion` | VARCHAR | 255 | `NOT NULL` | Condiciones del beneficio redimible |
| `recompensa` | `activo` | INTEGER | 1 | `NOT NULL`, `DEFAULT 1`, `CHECK (activo IN (0, 1))` | Estado de disponibilidad en el catálogo de canjes |

## 9. Tabla `puntos_historial` (Bitácora de acumulación y canje de puntos)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `puntos_historial` | `id_historial` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único del movimiento de puntos |
| `puntos_historial` | `id_usuario` | INTEGER | 11 | `FK → usuario(id_usuario)`, `NOT NULL`, `ON DELETE CASCADE` | Cliente titular del movimiento (`RF-040`) |
| `puntos_historial` | `id_recompensa` | INTEGER | 11 | `FK → recompensa(id_recompensa)`, `NULL`, `ON DELETE SET NULL` | Recompensa asociada cuando el movimiento es un canje (`NULL` si es compra/cumpleaños) |
| `puntos_historial` | `descripcion` | VARCHAR | 200 | `NOT NULL` | Concepto legible del movimiento (compra, bono cumpleaños o canje) |
| `puntos_historial` | `puntos_variacion` | INTEGER | 11 | `NOT NULL`, `CHECK (puntos_variacion <> 0)` | Valor positivo (`+`) en acumulación o negativo (`-`) en canje |
| `puntos_historial` | `codigo_cupon` | VARCHAR | 30 | `NULL` | Código único del cupón emitido cuando corresponde a un canje |
| `puntos_historial` | `fecha_movimiento` | TIMESTAMP | n/a | `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP` | Fecha y hora exacta de la transacción de puntos |

## 10. Tabla `administrador` (Credenciales de operadores del panel administrativo)

| Tabla | Columna | Tipo | Tamaño | Restricciones | Dominio / Regla de negocio |
|---|---|---|---|---|---|
| `administrador` | `id_admin` | INTEGER | 11 | `PK`, `AUTO_INCREMENT`, `NOT NULL` | Identificador único del administrador |
| `administrador` | `usuario_login` | VARCHAR | 50 | `NOT NULL`, `UNIQUE (uk_admin_login)` | Nombre de usuario único para acceso a `admin/login.php` (`RF-025`) |
| `administrador` | `password_hash` | VARCHAR | 255 | `NOT NULL` | Hash `bcrypt` con sal aleatoria (`$2y$10$...`, `RNF-005`) |
| `administrador` | `intentos_fallidos` | INTEGER | 11 | `NOT NULL`, `DEFAULT 0`, `CHECK (intentos_fallidos >= 0)` | Contador de intentos fallidos para bloqueo tras 5 intentos (`RF-026`) |
| `administrador` | `fecha_creacion` | TIMESTAMP | n/a | `NOT NULL`, `DEFAULT CURRENT_TIMESTAMP` | Fecha de alta de la cuenta administrativa |
