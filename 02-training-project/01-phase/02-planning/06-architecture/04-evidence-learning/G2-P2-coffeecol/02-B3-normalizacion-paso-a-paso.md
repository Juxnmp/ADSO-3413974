# B3 · Evidencia de Normalización Paso a Paso (0FN → 1FN → 2FN → 3FN) · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593101 · Criterio 3 (Peso 15)**

Siguiendo la sección 8 de `Plantillas_G2.md` y el criterio 3 de `Rubricas_G2.md`, se presenta la normalización paso a paso (`0FN → 1FN → 2FN → 3FN`) de **dos (2) estructuras reales del proyecto CoffeeCol**, escribiendo explícitamente las **Dependencias Funcionales ($DF$)** y mostrando el estado antes y después de cada forma normal:
1. **Caso 1 (Tabla con llave primaria compuesta que presenta grupos repetitivos y dependencias parciales en 2FN):** `reporte_pedido_detalle_0fn`.
2. **Caso 2 (Tabla con llave simple que presenta atributos multivaluados y dependencias transitivas en 3FN):** `catalogo_producto_cliente_0fn` (basada en las tablas `productos` y `pedidos` originales de `api/coffeecol.sql`).

---

## 1. Caso 1 · Normalización de `reporte_pedido_detalle` (Énfasis en Llave Compuesta y 2FN)

### 1.1 Estado Inicial en 0FN (Sin normalizar)

En la captura inicial de órdenes con sus artículos y direcciones del comprador se tenía la siguiente estructura plana con **llave primaria compuesta `(id_pedido, id_producto)`**, donde la columna `direcciones_cliente` almacenaba varias direcciones separadas por punto y coma:

`pedido_detalle_0fn`(**`id_pedido`**, **`id_producto`**, `numero_pedido`, `fecha_pedido`, `estado_pedido`, `id_usuario`, `nombre_cliente`, `email_cliente`, `direcciones_cliente`, `nombre_producto`, `precio_catalogo_producto`, `id_categoria`, `nombre_categoria`, `cantidad`, `precio_unitario_venta`)

| id_pedido | id_producto | numero_pedido | id_usuario | nombre_cliente | direcciones_cliente *(Multivaluado)* | nombre_producto | id_categoria | nombre_categoria | cantidad | precio_unitario_venta |
|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 21 | TAN-20261126-0101 | 1 | Juxn Mxthixs | `Casa: Calle 12 #5-34 Neiva; Oficina: Cra 5 #10-20 Neiva` | Geisha Huila Washed | 5 | Origen Especial | 2 | 89000.00 |
| 101 | 16 | TAN-20261126-0101 | 1 | Juxn Mxthixs | `Casa: Calle 12 #5-34 Neiva; Oficina: Cra 5 #10-20 Neiva` | Cápsulas Intenso x10 | 4 | Cápsulas | 1 | 24000.00 |

### 1.2 Paso 1: De 0FN a Primera Forma Normal (1FN)
- **Violación detectada en 0FN:** El atributo `direcciones_cliente` **no es atómico** (contiene múltiples ubicaciones de entrega en una misma celda) y genera grupos repetitivos por cada línea del pedido.
- **Transformación a 1FN:** Se extrae el atributo multivaluado a una tabla independiente **`usuario_direccion`** vinculada a `id_usuario`, dejando únicamente valores atómicos en cada celda:
  - **`usuario_direccion_1fn`**(**`id_direccion`**, `id_usuario`, `tipo`, `direccion`, `ciudad`, `departamento`, `es_principal`)
  - **`pedido_detalle_1fn`**(**`id_pedido`**, **`id_producto`**, `numero_pedido`, `fecha_pedido`, `estado_pedido`, `id_usuario`, `nombre_cliente`, `email_cliente`, `nombre_producto`, `precio_catalogo_producto`, `id_categoria`, `nombre_categoria`, `cantidad`, `precio_unitario_venta`)

### 1.3 Paso 2: De 1FN a Segunda Forma Normal (2FN — Eliminación de Dependencias Parciales sobre la Llave Compuesta)
- **Análisis de Dependencias Funcionales ($DF$) sobre la llave compuesta `(id_pedido, id_producto)`:**
  - **DF1 (Dependencia total de la llave compuesta):**
    $$(id\_pedido,\ id\_producto) \rightarrow cantidad,\ precio\_unitario\_venta$$
  - **DF2 (Dependencia parcial solo de `id_pedido`):**
    $$id\_pedido \rightarrow numero\_pedido,\ fecha\_pedido,\ estado\_pedido,\ id\_usuario,\ nombre\_cliente,\ email\_cliente$$
  - **DF3 (Dependencia parcial solo de `id_producto`):**
    $$id\_producto \rightarrow nombre\_producto,\ precio\_catalogo\_producto,\ id\_categoria,\ nombre\_categoria$$
- **Violación detectada en 1FN:** Existen **dependencias funcionales parciales** (`DF2` y `DF3`): los datos del pedido dependen solo de `id_pedido` y los datos del café dependen solo de `id_producto`.
- **Transformación a 2FN:** Se descompone en tres tablas para que todo atributo no clave dependa **totalmente** de su llave primaria:
  1. **`pedido_item_2fn`**(**`id_pedido`**, **`id_producto`**, `cantidad`, `precio_unitario_venta`) *(En el script físico se añade la llave sustituta `id_pedido_item PK` manteniendo `UNIQUE(id_pedido, id_producto)`).*
  2. **`pedido_2fn`**(**`id_pedido`**, `numero_pedido`, `fecha_pedido`, `estado_pedido`, `id_usuario`, `nombre_cliente`, `email_cliente`)
  3. **`producto_2fn`**(**`id_producto`**, `nombre_producto`, `precio_catalogo_producto`, `id_categoria`, `nombre_categoria`)

### 1.4 Paso 3: De 2FN a Tercera Forma Normal (3FN — Eliminación de Dependencias Transitivas)
- **Análisis de Dependencias Funcionales Transitivas ($DF$) en `pedido_2fn` y `producto_2fn`:**
  - En `pedido_2fn`: $$id\_pedido \rightarrow id\_usuario \quad \text{y} \quad id\_usuario \rightarrow nombre\_cliente,\ email\_cliente$$
  - En `producto_2fn`: $$id\_producto \rightarrow id\_categoria \quad \text{y} \quad id\_categoria \rightarrow nombre\_categoria$$
- **Violación detectada en 2FN:** `nombre_cliente` y `email_cliente` dependen transitivamente de `id_pedido` a través de `id_usuario`; `nombre_categoria` depende transitivamente de `id_producto` a través de `id_categoria`.
- **Resultado Final en 3FN (Sin dependencias parciales ni transitivas):**
  - **`usuario`**(**`id_usuario`**, `firebase_uid`, `nombre`, `email`, `puntos`, ...)
  - **`pedido`**(**`id_pedido`**, `numero_pedido`, `id_usuario` *[FK]*, `nombre_destinatario`, `telefono_contacto`, `ciudad_entrega`, `direccion_entrega`, `subtotal`, `costo_envio`, `total`, `estado`, `fecha_pedido`)
  - **`categoria_producto`**(**`id_categoria`**, `slug`, `nombre`, `descripcion`)
  - **`producto`**(**`id_producto`**, `id_categoria` *[FK]*, `nombre`, `descripcion`, `precio`, `precio_antes`, `rating_valor`, `rating_cantidad`, `unidad`, `badge`, `imagen_url`)
  - **`pedido_item`**(**`id_pedido_item`**, `id_pedido` *[FK]*, `id_producto` *[FK]*, `cantidad`, `precio_unitario`)

---

## 2. Caso 2 · Normalización de `fidelizacion_historial_canje` (Énfasis en Dependencia Transitiva en 3FN)

### 2.1 Estado Inicial en 0FN (Tabla de movimientos y canjes de puntos sin normalizar)

En el diseño inicial de `puntos_historial` junto con el arreglo de `api/recompensas.php`, si se almacenaban los datos del cliente y de la recompensa dentro del historial de movimientos con los favoritos del cliente en una lista separada por comas, se tenía:

`historial_canje_0fn`(**`id_historial`**, `id_usuario`, `firebase_uid`, `nombre_usuario`, `productos_favoritos_ids`, `codigo_recompensa`, `nombre_recompensa`, `puntos_requeridos_recompensa`, `prefijo_cupon_recompensa`, `descripcion_movimiento`, `puntos_variacion`, `codigo_cupon_emitido`, `fecha_movimiento`)

### 2.2 Paso 1 a 3: Resumen de Transformación 0FN → 1FN → 2FN → 3FN

| Paso | Violación detectada | Dependencias Funcionales ($DF$) escritas | Tablas resultantes |
|---|---|---|---|
| **0FN → 1FN** | `productos_favoritos_ids` (`"24, 25"`) contiene múltiples IDs de cafés favoritos en una sola columna. | Atributo multivaluado sobre `(id_usuario, id_producto)`. | Se extrae la tabla asociativa **`usuario_favorito`**(**`id_favorito`**, `id_usuario` *[FK]*, `id_producto` *[FK]*, `fecha_marcado`). |
| **1FN → 2FN** | La llave primaria de `historial_canje_1fn` es simple (`id_historial`), por lo que al estar en 1FN no existen dependencias parciales sobre llave compuesta. | $$id\_historial \rightarrow id\_usuario,\ codigo\_recompensa,\ puntos\_variacion,\ codigo\_cupon\_emitido,\ fecha\_movimiento$$ | Cumple 2FN; pasa al análisis de transitividad en 3FN. |
| **2FN → 3FN** | **Dos dependencias transitivas:**<br>1) Los atributos `nombre_recompensa`, `puntos_requeridos_recompensa` y `prefijo_cupon_recompensa` dependen de `codigo_recompensa`, no del movimiento individual.<br>2) `firebase_uid` y `nombre_usuario` dependen de `id_usuario`. | • $$id\_historial \rightarrow id\_recompensa \rightarrow codigo,\ nombre\_recompensa,\ puntos\_requeridos,\ prefijo\_cupon$$<br>• $$id\_historial \rightarrow id\_usuario \rightarrow firebase\_uid,\ nombre\_usuario$$ | 1) **`recompensa`**(**`id_recompensa`**, `codigo`, `nombre`, `puntos_requeridos`, `prefijo_cupon`, `descripcion`, `activo`)<br>2) **`puntos_historial`**(**`id_historial`**, `id_usuario` *[FK]*, `id_recompensa` *[FK NULL]*, `descripcion`, `puntos_variacion`, `codigo_cupon`, `fecha_movimiento`) |

---

## 3. Justificación de Desnormalización Controlada (Instantánea Histórica en `pedido`)

En el modelo final en 3FN se conservan de forma deliberada y justificada dos valores históricos en el momento de la compra:
1. **`pedido_item.precio_unitario`:** Aunque `producto.precio` almacena el precio actual de catálogo, si un café Geisha sube de $89.000 a $95.000 COP el mes siguiente, los pedidos históricos no deben alterar su valor facturado (`RNF-006`). Por tanto, `precio_unitario` en `pedido_item` representa el **precio histórico pactado en el instante de la transacción** (no es redundancia, sino un atributo temporal propio de la línea de venta).
2. **`pedido.nombre_destinatario`, `ciudad_entrega`, `direccion_entrega` y `telefono_contacto`:** Aunque el usuario tiene su libreta en `usuario_direccion`, un cliente puede enviar un pedido como regalo a otra dirección o modificar su libreta meses después; guardar la dirección textual de despacho en `pedido` preserva la inmutabilidad legal del comprobante de comercio electrónico (Ley 527 de 1999, `RNF-022`).
