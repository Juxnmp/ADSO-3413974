-- ============================================================================
-- B5 · SCRIPT SQL DDL PARA MARIADB 10.4 / MYSQL 8.0 (3FN) · COFFEECOL / TANTICO CAFÉ
-- Ficha 3413974 · ADSO · Competencia 220501095 (RAP 593101)
-- Motor objetivo: MariaDB 10.4 / MySQL 8.0 (InnoDB, utf8mb4)
-- 100 % consistente con el Modelo Lógico (B2), Diccionario de Datos (B4) y Script SQLite (04-B5-script-sql-coffeecol.sql)
-- ============================================================================

DROP DATABASE IF EXISTS coffeecol;
CREATE DATABASE coffeecol CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE coffeecol;

-- 1. Tabla usuario
CREATE TABLE usuario (
    id_usuario         INT          NOT NULL AUTO_INCREMENT,
    firebase_uid       VARCHAR(128) NOT NULL,
    nombre             VARCHAR(100) NOT NULL,
    email              VARCHAR(150) NOT NULL,
    foto_url           VARCHAR(500) NULL,
    fecha_nacimiento   DATE         NULL,
    puntos             INT          NOT NULL DEFAULT 0,
    anio_bono_cumple   INT          NULL,
    fecha_registro     TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_usuario          PRIMARY KEY (id_usuario),
    CONSTRAINT uk_usuario_firebase UNIQUE (firebase_uid),
    CONSTRAINT uk_usuario_email    UNIQUE (email),
    CONSTRAINT ck_usuario_puntos   CHECK (puntos >= 0),
    CONSTRAINT ck_usuario_anio     CHECK (anio_bono_cumple IS NULL OR anio_bono_cumple >= 2024)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Tabla usuario_direccion (Entidad débil -> ON DELETE CASCADE)
CREATE TABLE usuario_direccion (
    id_direccion       INT          NOT NULL AUTO_INCREMENT,
    id_usuario         INT          NOT NULL,
    tipo               VARCHAR(30)  NOT NULL DEFAULT 'Casa',
    direccion          VARCHAR(255) NOT NULL,
    ciudad             VARCHAR(100) NOT NULL DEFAULT 'Neiva',
    departamento       VARCHAR(100) NOT NULL DEFAULT 'Huila',
    es_principal       INT          NOT NULL DEFAULT 0,
    CONSTRAINT pk_usuario_direccion PRIMARY KEY (id_direccion),
    CONSTRAINT fk_direccion_usuario FOREIGN KEY (id_usuario)
        REFERENCES usuario (id_usuario) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT ck_direccion_principal CHECK (es_principal IN (0, 1))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Tabla categoria_producto
CREATE TABLE categoria_producto (
    id_categoria       INT          NOT NULL AUTO_INCREMENT,
    slug               VARCHAR(50)  NOT NULL,
    nombre             VARCHAR(80)  NOT NULL,
    descripcion        VARCHAR(200) NOT NULL,
    CONSTRAINT pk_categoria_producto PRIMARY KEY (id_categoria),
    CONSTRAINT uk_categoria_slug     UNIQUE (slug)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Tabla producto (ON DELETE RESTRICT hacia categoria_producto)
CREATE TABLE producto (
    id_producto        INT           NOT NULL AUTO_INCREMENT,
    id_categoria       INT           NOT NULL,
    nombre             VARCHAR(100)  NOT NULL,
    descripcion        TEXT          NULL,
    precio             DECIMAL(10,2) NOT NULL,
    precio_antes       DECIMAL(10,2) NULL,
    rating_valor       DECIMAL(2,1)  NOT NULL DEFAULT 5.0,
    rating_cantidad    INT           NOT NULL DEFAULT 0,
    unidad             VARCHAR(50)   NOT NULL,
    badge              VARCHAR(50)   NULL,
    imagen_url         VARCHAR(255)  NULL,
    CONSTRAINT pk_producto              PRIMARY KEY (id_producto),
    CONSTRAINT fk_producto_categoria    FOREIGN KEY (id_categoria)
        REFERENCES categoria_producto (id_categoria) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT ck_producto_precio       CHECK (precio > 0),
    CONSTRAINT ck_producto_precio_antes CHECK (precio_antes IS NULL OR precio_antes > precio),
    CONSTRAINT ck_producto_rating       CHECK (rating_valor >= 0.0 AND rating_valor <= 5.0),
    CONSTRAINT ck_producto_rating_cant  CHECK (rating_cantidad >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Tabla usuario_favorito (Intermedia N:M -> ON DELETE CASCADE)
CREATE TABLE usuario_favorito (
    id_favorito        INT       NOT NULL AUTO_INCREMENT,
    id_usuario         INT       NOT NULL,
    id_producto        INT       NOT NULL,
    fecha_marcado      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_usuario_favorito  PRIMARY KEY (id_favorito),
    CONSTRAINT uk_favorito_unico    UNIQUE (id_usuario, id_producto),
    CONSTRAINT fk_favorito_usuario  FOREIGN KEY (id_usuario)
        REFERENCES usuario (id_usuario) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_favorito_producto FOREIGN KEY (id_producto)
        REFERENCES producto (id_producto) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Tabla pedido (ON DELETE RESTRICT hacia usuario)
CREATE TABLE pedido (
    id_pedido           INT           NOT NULL AUTO_INCREMENT,
    numero_pedido       VARCHAR(25)   NOT NULL,
    id_usuario          INT           NOT NULL,
    nombre_destinatario VARCHAR(120)  NOT NULL,
    telefono_contacto   VARCHAR(20)   NOT NULL,
    ciudad_entrega      VARCHAR(100)  NOT NULL,
    direccion_entrega   VARCHAR(255)  NOT NULL,
    subtotal            DECIMAL(10,2) NOT NULL,
    costo_envio         DECIMAL(10,2) NOT NULL,
    total               DECIMAL(10,2) NOT NULL,
    estado              VARCHAR(20)   NOT NULL DEFAULT 'pendiente',
    fecha_pedido        TIMESTAMP     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_pedido          PRIMARY KEY (id_pedido),
    CONSTRAINT uk_pedido_numero   UNIQUE (numero_pedido),
    CONSTRAINT fk_pedido_usuario  FOREIGN KEY (id_usuario)
        REFERENCES usuario (id_usuario) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT ck_pedido_subtotal CHECK (subtotal >= 0),
    CONSTRAINT ck_pedido_envio    CHECK (costo_envio IN (0, 12000)),
    CONSTRAINT ck_pedido_total    CHECK (total >= subtotal),
    CONSTRAINT ck_pedido_estado   CHECK (estado IN ('pendiente', 'procesando', 'enviado', 'entregado', 'cancelado'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. Tabla pedido_item (Intermedia N:M -> ON DELETE CASCADE en pedido, RESTRICT en producto)
CREATE TABLE pedido_item (
    id_pedido_item     INT           NOT NULL AUTO_INCREMENT,
    id_pedido          INT           NOT NULL,
    id_producto        INT           NOT NULL,
    cantidad           INT           NOT NULL,
    precio_unitario    DECIMAL(10,2) NOT NULL,
    CONSTRAINT pk_pedido_item       PRIMARY KEY (id_pedido_item),
    CONSTRAINT uk_pedido_item_unico UNIQUE (id_pedido, id_producto),
    CONSTRAINT fk_item_pedido       FOREIGN KEY (id_pedido)
        REFERENCES pedido (id_pedido) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_item_producto     FOREIGN KEY (id_producto)
        REFERENCES producto (id_producto) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT ck_item_cantidad     CHECK (cantidad > 0),
    CONSTRAINT ck_item_precio       CHECK (precio_unitario > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Tabla recompensa
CREATE TABLE recompensa (
    id_recompensa      INT          NOT NULL AUTO_INCREMENT,
    codigo             VARCHAR(40)  NOT NULL,
    nombre             VARCHAR(100) NOT NULL,
    puntos_requeridos  INT          NOT NULL,
    prefijo_cupon      VARCHAR(20)  NOT NULL,
    descripcion        VARCHAR(255) NOT NULL,
    activo             INT          NOT NULL DEFAULT 1,
    CONSTRAINT pk_recompensa        PRIMARY KEY (id_recompensa),
    CONSTRAINT uk_recompensa_codigo UNIQUE (codigo),
    CONSTRAINT ck_recompensa_puntos CHECK (puntos_requeridos > 0),
    CONSTRAINT ck_recompensa_activo CHECK (activo IN (0, 1))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 9. Tabla puntos_historial (ON DELETE CASCADE en usuario, SET NULL en recompensa)
CREATE TABLE puntos_historial (
    id_historial       INT          NOT NULL AUTO_INCREMENT,
    id_usuario         INT          NOT NULL,
    id_recompensa      INT          NULL,
    descripcion        VARCHAR(200) NOT NULL,
    puntos_variacion   INT          NOT NULL,
    codigo_cupon       VARCHAR(30)  NULL,
    fecha_movimiento   TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_puntos_historial     PRIMARY KEY (id_historial),
    CONSTRAINT fk_historial_usuario    FOREIGN KEY (id_usuario)
        REFERENCES usuario (id_usuario) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_historial_recompensa FOREIGN KEY (id_recompensa)
        REFERENCES recompensa (id_recompensa) ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT ck_historial_variacion  CHECK (puntos_variacion <> 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 10. Tabla administrador
CREATE TABLE administrador (
    id_admin           INT          NOT NULL AUTO_INCREMENT,
    usuario_login      VARCHAR(50)  NOT NULL,
    password_hash      VARCHAR(255) NOT NULL,
    intentos_fallidos  INT          NOT NULL DEFAULT 0,
    fecha_creacion     TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_administrador  PRIMARY KEY (id_admin),
    CONSTRAINT uk_admin_login    UNIQUE (usuario_login),
    CONSTRAINT ck_admin_intentos CHECK (intentos_fallidos >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================================
-- DATOS SEMILLA DE VERIFICACIÓN (Tomados de api/coffeecol.sql y recompensas.php)
-- ============================================================================

INSERT INTO categoria_producto (slug, nombre, descripcion) VALUES
('tueste-claro',    'Tueste Claro',    'Conserva acidez brillante y notas florales de alta montaña.'),
('tueste-medio',    'Tueste Medio',    'Equilibrio entre dulzor a panela, cuerpo sedoso y notas achocolatadas.'),
('tueste-oscuro',   'Tueste Oscuro',   'Alta intensidad, crema densa y notas de cacao amargo para espresso.'),
('capsulas',        'Cápsulas',        'Cápsulas compatibles con Nespresso con café 100% de especialidad.'),
('origen-especial', 'Origen Especial', 'Microlotes exóticos del Huila con puntaje SCA superior a 87 puntos.');

INSERT INTO producto (id_categoria, nombre, descripcion, precio, precio_antes, rating_valor, rating_cantidad, unidad, badge, imagen_url) VALUES
(1, 'Aurora Claro Huila',        'Café de tueste claro cultivado en el Macizo Colombiano. Notas de jazmín y durazno.', 42000.00, NULL,     4.8, 124, '250 g',       'Nuevo',    'assets/imagenes/aurora.jpg'),
(2, 'Selección Supremo Medio',   'Café excelso supremo con tueste medio. Notas de chocolate amargo y caramelo.',       32000.00, NULL,     4.7, 340, '500 g',       'Popular',  'assets/imagenes/supremo.jpg'),
(3, 'Noche de Huila Oscuro',     'Tueste oscuro con corazón del Huila. Ideal para moka y espresso italiano.',          30000.00, 36000.00, 4.5, 188, '500 g',       '-17%',     'assets/imagenes/noche.jpg'),
(4, 'Cápsulas Intenso x10',      'Compatible Nespresso. Intensidad 10/10, tueste oscuro y crema perfecta.',            24000.00, NULL,     4.6, 531, 'Caja x 10 ud','Popular',  'assets/imagenes/capsulas.jpg'),
(5, 'Geisha Huila Washed',       'Varietal Geisha de microlote en El Pital, Huila. Puntuado 90+ SCA.',                 89000.00, NULL,     5.0,  38, '100 g',       'Especial', 'assets/imagenes/geisha.jpg'),
(5, 'Tabi Anaerobic Huila',      'Varietal Tabi en fermentación anaeróbica 72 h, Huila. Notas de ciruela.',            95000.00, NULL,     4.9,  19, '100 g',       'Nuevo',    'assets/imagenes/tabi.jpg');

INSERT INTO recompensa (codigo, nombre, puntos_requeridos, prefijo_cupon, descripcion, activo) VALUES
('descuento_10', 'Bono 10% de Descuento',       300,  'TAN-DESC10', 'Aplica un 10% de descuento en tu próxima compra.', 1),
('cafe_gratis',  'Bono Café de la Casa Gratis', 500,  'TAN-CAFE',   'Válido por un café filtrado o espresso gratis.',   1),
('kit_premium',  'Kit Catador Premium Tantico', 1000, 'TAN-KIT',    'Kit de lujo con café Geisha 250g y taza Tantico.', 1);

INSERT INTO usuario (firebase_uid, nombre, email, fecha_nacimiento, puntos, anio_bono_cumple) VALUES
('lNvjG4GcYZMwuYS6QnToQJXkjAc2', 'Juxn Mxthixs', 'juxnmp@users.noreply.github.com', '2005-05-11', 302, 2026);

INSERT INTO usuario_direccion (id_usuario, tipo, direccion, ciudad, departamento, es_principal) VALUES
(1, 'Casa', 'Calle 12 # 5-34 Barrio Centro', 'Neiva', 'Huila', 1);

INSERT INTO usuario_favorito (id_usuario, id_producto) VALUES
(1, 5),
(1, 6);

INSERT INTO pedido (numero_pedido, id_usuario, nombre_destinatario, telefono_contacto, ciudad_entrega, direccion_entrega, subtotal, costo_envio, total, estado) VALUES
('TAN-20261126-0001', 1, 'Juxn Mxthixs', '3154829100', 'Neiva', 'Calle 12 # 5-34 Barrio Centro', 202000.00, 0.00, 202000.00, 'pendiente');

INSERT INTO pedido_item (id_pedido, id_producto, cantidad, precio_unitario) VALUES
(1, 5, 2, 89000.00),
(1, 4, 1, 24000.00);

INSERT INTO puntos_historial (id_usuario, id_recompensa, descripcion, puntos_variacion, codigo_cupon) VALUES
(1, NULL, '🎂 Bono anual de cumpleaños otorgado (2026)', 100,  NULL),
(1, NULL, '🛍️ Compra Pedido #TAN-20261126-0001',        202,  NULL);

INSERT INTO administrador (usuario_login, password_hash, intentos_fallidos) VALUES
('admin', '$2y$10$wH9vYQ8bYfZK6z0zWlYw6eGZK8FhP9gHqk7W8QyZrWZfX1FJZr8eK', 0);
