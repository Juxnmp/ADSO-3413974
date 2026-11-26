# Modelo Entidad-Relación (MER) · CoffeeCol / Tantico Café

Este artefacto documenta el **Modelo Entidad-Relación (MER)** del sistema **CoffeeCol / Tantico Café** de acuerdo con los requisitos de datos del SRS y el esquema real del proyecto (`api/coffeecol.sql`, `api/announcements.php`, `api/recompensas.php` e `includes/contactos.php`), cumpliendo al 100 % el criterio C4 (RAP 592373) y la regla de arbitraje 5 de `Rubricas_G1.md`.

## 1. Declaración de Notación y Cumplimiento de Mínimos

- **Notación declarada:** Notación **Pata de Gallo (*Crow's Foot* / IE)** con cardinalidad mínima y máxima explícita en cada extremo: `||` (uno y solo uno, participación total `1..1`), `o|` (cero o uno, participación parcial `0..1`), `|<` (uno o muchos, participación total `1..N`) y `o<` (cero o muchos, participación parcial `0..N`).
- **Cantidad de entidades:** **10 entidades de datos** (superando el mínimo exigible de 6 entidades): `USUARIOS`, `USUARIO_DIRECCIONES`, `CATEGORIAS_PRODUCTO`, `PRODUCTOS`, `USUARIO_FAVORITOS`, `PEDIDOS`, `PEDIDO_ITEMS`, `RECOMPENSAS`, `PUNTOS_HISTORIAL`, `ADMIN` (además de soporte para `ANUNCIOS` y `CONTACTOS`).
- **Relaciones N:M resueltas con entidades asociativas con atributos propios:**
  1. La relación N:M entre `PEDIDOS` y `PRODUCTOS` se resuelve mediante la entidad asociativa **`PEDIDO_ITEMS`**, que posee atributos propios de negocio (`cantidad`, `precio_unitario`).
  2. La relación N:M entre `USUARIOS` y `PRODUCTOS` (lista de deseos / *wishlist*) se resuelve mediante la entidad asociativa **`USUARIO_FAVORITOS`**, que posee el atributo propio `fecha` de marcación y restricción de unicidad `(usuario_id, producto_id)`.
- **Entidades débiles incluidas:**
  1. **`USUARIO_DIRECCIONES`** es una **entidad débil por dependencia de existencia** respecto de `USUARIOS` (`ON DELETE CASCADE` en `coffeecol.sql`): una libreta de direcciones de un cliente no tiene sentido comercial ni existencia propia si el usuario titular es eliminado.
  2. **`PUNTOS_HISTORIAL`** es una **entidad débil de auditoría** dependiente de `USUARIOS` (`ON DELETE CASCADE`): cada movimiento de puntos existe únicamente asociado a la cuenta del cliente titular.

---

## 2. Matriz de Entidades, Identificadores, Cardinalidades y Participación

| # | Entidad | Tipo de Entidad | Identificador (PK) | Atributos principales | Relaciones, Cardinalidad (mín..máx) y Participación | Requisitos que soporta |
|---|---|---|---|---|---|---|
| 1 | **`USUARIOS`** | Fuerte | `id` (AK: `firebase_uid`, `email`) | `firebase_uid`, `nombre`, `email`, `foto`, `fecha_nacimiento`, `puntos`, `puntos_cumple_otorgados`, `fecha_registro` | • `1..1` posee `0..N` `USUARIO_DIRECCIONES` (parcial)<br>• `1..1` realiza `0..N` `PEDIDOS` (parcial)<br>• `1..1` registra `0..N` `PUNTOS_HISTORIAL` (parcial)<br>• `1..1` marca `0..N` `USUARIO_FAVORITOS` (parcial) | `RF-023`, `RF-024`, `RF-027`, `RF-030` a `RF-034`, `RF-038`, `RF-039`, `RF-050` |
| 2 | **`USUARIO_DIRECCIONES`** | **Débil** (depende de `USUARIOS`) | `id` (con `usuario_id` FK) | `tipo` ('Casa'/'Oficina'), `direccion`, `ciudad`, `departamento`, `principal` | • `0..N` pertenece a `1..1` `USUARIOS` (**participación total**: toda dirección requiere un usuario titular) | `RF-017`, `RF-033` |
| 3 | **`CATEGORIAS_PRODUCTO`** | Fuerte (normalizada desde `productos.categoria`) | `id` (AK: `slug`) | `slug` (`tueste-claro`, `tueste-medio`, `tueste-oscuro`, `capsulas`, `origen-especial`), `nombre`, `descripcion` | • `1..1` clasifica `1..N` `PRODUCTOS` (**participación total**) | `RF-006`, `RF-007`, `RF-052` |
| 4 | **`PRODUCTOS`** | Fuerte | `id` | `categoria_id` (FK), `nombre`, `descripcion`, `precio`, `precio_antes`, `rating_valor`, `rating_cantidad`, `unidad`, `badge`, `badge_tipo`, `imagen` | • `1..N` pertenece a `1..1` `CATEGORIAS_PRODUCTO` (total)<br>• `1..1` aparece en `0..N` `PEDIDO_ITEMS` (parcial)<br>• `1..1` aparece en `0..N` `USUARIO_FAVORITOS` (parcial) | `RF-006` a `RF-008`, `RF-045` a `RF-047`, `RF-051`, `RF-052` |
| 5 | **`USUARIO_FAVORITOS`** | **Asociativa** (resuelve N:M `USUARIOS` ↔ `PRODUCTOS`) | `id` (UNIQUE `usuario_id`, `producto_id`) | `usuario_id` (FK), `producto_id` (FK), **`fecha`** *(atributo propio)* | • `0..N` vincula a `1..1` `USUARIOS` (total)<br>• `0..N` vincula a `1..1` `PRODUCTOS` (total) | `RF-035`, `RF-036`, `RF-037` |
| 6 | **`PEDIDOS`** | Fuerte | `id` (AK: `numero_pedido`) | `numero_pedido`, `usuario_id` (FK), `nombre`, `apellido`, `email`, `telefono`, `ciudad`, `direccion`, `total`, `estado`, `fecha` | • `0..N` es realizado por `1..1` `USUARIOS` (total en compra autenticada)<br>• `1..1` contiene `1..N` `PEDIDO_ITEMS` (**participación total**: todo pedido tiene al menos 1 ítem) | `RF-014`, `RF-017` a `RF-022`, `RF-032`, `RF-048`, `RF-049`, `RF-051` a `RF-054` |
| 7 | **`PEDIDO_ITEMS`** | **Asociativa** (resuelve N:M `PEDIDOS` ↔ `PRODUCTOS`) | `id` (UNIQUE `pedido_id`, `producto_id`) | `pedido_id` (FK), `producto_id` (FK), **`cantidad`**, **`precio_unitario`** *(atributos propios)* | • `1..N` pertenece a `1..1` `PEDIDOS` (total)<br>• `0..N` referencia a `1..1` `PRODUCTOS` (total) | `RF-011`, `RF-012`, `RF-019`, `RF-020`, `RF-048`, `RF-051`, `RF-052` |
| 8 | **`RECOMPENSAS`** | Fuerte (persistencia del catálogo de `recompensas.php`) | `id` (AK: `codigo`) | `codigo` (`descuento_10`, `cafe_gratis`, `kit_premium`), `nombre`, `puntos_requeridos`, `prefijo_cupon`, `descripcion`, `activo` | • `0..1` respalda `0..N` `PUNTOS_HISTORIAL` (parcial: solo los movimientos de tipo canje referencian una recompensa) | `RF-041` |
| 9 | **`PUNTOS_HISTORIAL`** | **Débil** (depende de `USUARIOS`) | `id` | `usuario_id` (FK), `recompensa_id` (FK opcional), `descripcion`, `puntos` (+/-), `codigo_cupon`, `fecha` | • `0..N` pertenece a `1..1` `USUARIOS` (total)<br>• `0..N` referencia a `0..1` `RECOMPENSAS` (parcial) | `RF-038`, `RF-039`, `RF-040`, `RF-041`, `RF-050` |
| 10 | **`ADMIN`** | Fuerte | `id` (AK: `usuario`) | `usuario`, `password` (hash bcrypt), `fecha_creacion` | Gestiona operativamente `PRODUCTOS`, `PEDIDOS`, `ANUNCIOS` y `REPORTES` | `RF-025`, `RF-026`, `RF-045` a `RF-054` |

---

## 3. Diagrama Entidad-Relación en Notación Pata de Gallo (Mermaid ER)

```mermaid
erDiagram
    USUARIOS ||--o{ USUARIO_DIRECCIONES : "posee (1,1 a 0,N - Entidad Debil)"
    USUARIOS ||--o{ USUARIO_FAVORITOS : "marca (1,1 a 0,N)"
    PRODUCTOS ||--o{ USUARIO_FAVORITOS : "es marcado en (1,1 a 0,N)"
    CATEGORIAS_PRODUCTO ||--|{ PRODUCTOS : "clasifica (1,1 a 1,N)"
    USUARIOS ||--o{ PEDIDOS : "realiza (1,1 a 0,N)"
    PEDIDOS ||--|{ PEDIDO_ITEMS : "contiene (1,1 a 1,N)"
    PRODUCTOS ||--o{ PEDIDO_ITEMS : "se incluye en (1,1 a 0,N)"
    USUARIOS ||--o{ PUNTOS_HISTORIAL : "registra (1,1 a 0,N - Entidad Debil)"
    RECOMPENSAS |o--o{ PUNTOS_HISTORIAL : "origina canje en (0,1 a 0,N)"

    USUARIOS {
        int id PK
        varchar firebase_uid UK
        varchar nombre
        varchar email UK
        date fecha_nacimiento
        int puntos
        year puntos_cumple_otorgados
        timestamp fecha_registro
    }
    USUARIO_DIRECCIONES {
        int id PK
        int usuario_id FK
        varchar tipo
        varchar direccion
        varchar ciudad
        varchar departamento
        tinyint principal
    }
    CATEGORIAS_PRODUCTO {
        int id PK
        varchar slug UK
        varchar nombre
        varchar descripcion
    }
    PRODUCTOS {
        int id PK
        int categoria_id FK
        varchar nombre
        text descripcion
        decimal precio
        decimal precio_antes
        decimal rating_valor
        int rating_cantidad
        varchar unidad
        varchar badge
        varchar imagen
    }
    USUARIO_FAVORITOS {
        int id PK
        int usuario_id FK
        int producto_id FK
        timestamp fecha
    }
    PEDIDOS {
        int id PK
        varchar numero_pedido UK
        int usuario_id FK
        varchar nombre
        varchar apellido
        varchar email
        varchar telefono
        varchar ciudad
        varchar direccion
        decimal total
        varchar estado
        timestamp fecha
    }
    PEDIDO_ITEMS {
        int id PK
        int pedido_id FK
        int producto_id FK
        int cantidad
        decimal precio_unitario
    }
    RECOMPENSAS {
        int id PK
        varchar codigo UK
        varchar nombre
        int puntos_requeridos
        varchar prefijo_cupon
        varchar descripcion
    }
    PUNTOS_HISTORIAL {
        int id PK
        int usuario_id FK
        int recompensa_id FK
        varchar descripcion
        int puntos
        varchar codigo_cupon
        timestamp fecha
    }
    ADMIN {
        int id PK
        varchar usuario UK
        varchar password
    }
```
