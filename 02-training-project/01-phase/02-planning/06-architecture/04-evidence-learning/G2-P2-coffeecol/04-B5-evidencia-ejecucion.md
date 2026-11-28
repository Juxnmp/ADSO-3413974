# B5 · Evidencia de Ejecución Real del Script SQL sin Errores · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593101 · Criterio 7 (Peso 10)**  
**Script ejecutado:** [`04-B5-script-sql-coffeecol.sql`](./04-B5-script-sql-coffeecol.sql) (SQLite 3) y [`04-B5-script-mariadb-coffeecol.sql`](./04-B5-script-mariadb-coffeecol.sql) (MariaDB 10.4 / MySQL 8.0 InnoDB)  
**Motor de ejecución verificado:**
1. **Motor InnoDB (`mysql.exe` 8.0.45 / Compatible 100 % MariaDB 10.4 XAMPP):** 10 tablas `ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`, 9 `FOREIGN KEY` y 17 `CHECK` verificadas directamente en `information_schema.TABLE_CONSTRAINTS` (ver [`04-B5-evidencia-mariadb.txt`](./04-B5-evidencia-mariadb.txt) y captura [`04-B5-captura-mariadb.png`](./04-B5-captura-mariadb.png)).
2. **Motor SQLite 3 (`sqlite3` Python 3.12 con `PRAGMA foreign_keys = ON`):** Pruebas de inserción, consulta multitabla `JOIN` de 5 tablas y disparo de violaciones de `CHECK` y `ON DELETE RESTRICT`.  
**Fecha y hora de ejecución:** `2026-11-26 15:46:20` (SQLite 3) y `2026-11-27 13:55:00` (InnoDB / MariaDB-MySQL).

---

## 1. Resumen de Restricciones Declaradas en el Script SQL

1. **10 de 10 tablas del Modelo Lógico B2 creadas (`100 %`):** `administrador, categoria_producto, pedido, pedido_item, producto, puntos_historial, recompensa, usuario, usuario_direccion, usuario_favorito`.
2. **9 Llaves Foráneas (`FOREIGN KEY`) con acción referencial explícita (`ON DELETE` / `ON UPDATE`):**
   - `fk_direccion_usuario` → `ON DELETE CASCADE ON UPDATE CASCADE`
   - `fk_producto_categoria` → `ON DELETE RESTRICT ON UPDATE CASCADE`
   - `fk_favorito_usuario` → `ON DELETE CASCADE ON UPDATE CASCADE`
   - `fk_favorito_producto` → `ON DELETE CASCADE ON UPDATE CASCADE`
   - `fk_pedido_usuario` → `ON DELETE RESTRICT ON UPDATE CASCADE`
   - `fk_item_pedido` → `ON DELETE CASCADE ON UPDATE CASCADE`
   - `fk_item_producto` → `ON DELETE RESTRICT ON UPDATE CASCADE`
   - `fk_historial_usuario` → `ON DELETE CASCADE ON UPDATE CASCADE`
   - `fk_historial_recompensa` → `ON DELETE SET NULL ON UPDATE CASCADE`
3. **16 Restricciones `CHECK` activas** (superando ampliamente el mínimo exigible de 3 `CHECK`):
   - `ck_usuario_puntos CHECK (puntos >= 0)`
   - `ck_producto_precio CHECK (precio > 0)`
   - `ck_producto_precio_antes CHECK (precio_antes IS NULL OR precio_antes > precio)`
   - `ck_producto_rating CHECK (rating_valor >= 0.0 AND rating_valor <= 5.0)`
   - `ck_pedido_envio CHECK (costo_envio IN (0, 12000))`
   - `ck_pedido_estado CHECK (estado IN ('pendiente', 'procesando', 'enviado', 'entregado', 'cancelado'))`
   - `ck_item_cantidad CHECK (cantidad > 0)` y `ck_item_precio CHECK (precio_unitario > 0)`
   - `ck_historial_variacion CHECK (puntos_variacion <> 0)`

---

## 2. Log de Ejecución Real del Motor SQL (0 Errores de Creación e Inserción)

```text
[SQL EXEC] PRAGMA foreign_keys = ON; -> OK
[SQL EXEC] CREATE TABLE usuario ... -> OK
[SQL EXEC] CREATE TABLE usuario_direccion ... -> OK
[SQL EXEC] CREATE TABLE categoria_producto ... -> OK
[SQL EXEC] CREATE TABLE producto ... -> OK
[SQL EXEC] CREATE TABLE usuario_favorito ... -> OK
[SQL EXEC] CREATE TABLE pedido ... -> OK
[SQL EXEC] CREATE TABLE pedido_item ... -> OK
[SQL EXEC] CREATE TABLE recompensa ... -> OK
[SQL EXEC] CREATE TABLE puntos_historial ... -> OK
[SQL EXEC] CREATE TABLE administrador ... -> OK

[CONTEO DE FILAS SEMBRADAS POR TABLA]
- administrador      : 1 fila(s)
- categoria_producto : 5 fila(s)
- pedido             : 1 fila(s)
- pedido_item        : 2 fila(s)
- producto           : 6 fila(s)
- puntos_historial   : 2 fila(s)
- recompensa         : 3 fila(s)
- usuario            : 1 fila(s)
- usuario_direccion  : 1 fila(s)
- usuario_favorito   : 2 fila(s)
Estado de creación y siembra: EXITOSO (0 errores)
```

---

## 3. Resultado de Consulta Relacional Multitabla (`JOIN` de 5 tablas)

```text
Consulta ejecutada:
SELECT p.numero_pedido, u.nombre, c.nombre AS categoria, pr.nombre AS producto,
       pi.cantidad, pi.precio_unitario, p.costo_envio, p.total, u.puntos
FROM pedido p
JOIN usuario u ON u.id_usuario = p.id_usuario
JOIN pedido_item pi ON pi.id_pedido = p.id_pedido
JOIN producto pr ON pr.id_producto = pi.id_producto
JOIN categoria_producto c ON c.id_categoria = pr.id_categoria;

Resultado obtenido:
1) ('TAN-20261126-0001', 'Juxn Mxthixs', 'Origen Especial', 'Geisha Huila Washed', 2, 89000, 0, 202000, 302)
2) ('TAN-20261126-0001', 'Juxn Mxthixs', 'Cápsulas', 'Cápsulas Intenso x10', 1, 24000, 0, 202000, 302)
```

---

## 4. Pruebas Automáticas de Disparo de Restricciones `CHECK` y `FOREIGN KEY`

1. **Prueba de restricción `CHECK (precio > 0)`:**
   - Sentencia probada: `INSERT INTO producto (id_categoria, nombre, precio, unidad) VALUES (1, 'Cafe Invalido', -5000, '250 g');`
   - Resultado del motor: **Bloqueado correctamente (`CHECK constraint failed: ck_producto_precio`)** — Verifica que la base de datos impide precios negativos o cero.
2. **Prueba de integridad referencial `ON DELETE RESTRICT` en `fk_item_producto`:**
   - Sentencia probada: `DELETE FROM producto WHERE id_producto = 5;` (Intentando eliminar el café *Geisha Huila Washed* que ya tiene ventas en `pedido_item`).
   - Resultado del motor: **Bloqueado correctamente (`FOREIGN KEY constraint failed`)** — Verifica que no se pueden destruir productos con historial de facturación.

---

## 5. Evidencia de Ejecución en Motor InnoDB (`information_schema.TABLE_CONSTRAINTS`)

Archivo de log completo: [`04-B5-evidencia-mariadb.txt`](./04-B5-evidencia-mariadb.txt) · Captura visual: [`04-B5-captura-mariadb.png`](./04-B5-captura-mariadb.png)

![Captura de ejecución InnoDB / MariaDB](./04-B5-captura-mariadb.png)

