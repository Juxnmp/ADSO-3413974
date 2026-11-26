# B1 y B2 · Modelo Conceptual Ajustado, Reglas de Transformación y Modelo Lógico Relacional (3FN) · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593101 · Criterios 1 (Peso 15) y 2 (Peso 15)**

Este artefacto toma el Modelo Entidad-Relación del análisis (`G1-P2-coffeecol/04-modelo-entidad-relacion.md`) y el archivo `api/coffeecol.sql` original del proyecto `estiben08/cafe`, los ajusta a las especificaciones de una base de datos relacional transaccional (**MariaDB 10.4 InnoDB / SQL ANSI**) y aplica las reglas formales de transformación para obtener el **Modelo Lógico Relacional de 10 tablas en Tercera Forma Normal (3FN)**.

---

## 1. Modelo Conceptual Ajustado al Motor Relacional (Artefacto B1)

- **Justificación del tipo de base de datos (Relacional RDBMS — MariaDB 10.4 InnoDB):** El dominio de comercio electrónico y fidelización de *CoffeeCol / Tantico Café* exige consistencia fuerte (transacciones ACID en `RNF-015` para que ningún pedido descuente o acredite puntos parcialmente), integridad referencial declarativa (`FOREIGN KEY` con acciones `ON DELETE RESTRICT / CASCADE`), validación de dominio mediante restricciones `CHECK` (precios y cantidades estrictamente positivos, saldos de puntos no negativos) y consultas analíticas agregadas (`JOIN`, `GROUP BY`, `SUM`, `AVG`) para el panel de reportes (`RF-051` a `RF-054`).
- **Ajustes realizados sobre el MER de la Guía 1 y sobre `api/coffeecol.sql`:**
  1. Se estandarizaron todos los nombres de tablas en **singular y `snake_case`** (`usuario`, `usuario_direccion`, `categoria_producto`, `producto`, `usuario_favorito`, `pedido`, `pedido_item`, `recompensa`, `puntos_historial`, `administrador`) con llaves primarias `id_<tabla>`.
  2. Se extrajo el atributo repetido `categoria` de `productos` hacia la entidad fuerte **`categoria_producto`** (relación `1:N`, eliminando dependencia transitiva y anomalías de actualización).
  3. Se formalizó el catálogo de **`recompensa`** (que en `api/recompensas.php` estaba en un arreglo PHP) como entidad persistente relacionada `1:N` con **`puntos_historial`**.
  4. Se vincularon formalmente **`pedido`** y **`usuario`** mediante `id_usuario` (`FK`) conservando los campos de destinatario y dirección de entrega del pedido como instantánea histórica del despacho.

---

## 2. Cuadro de Reglas de Transformación Conceptual → Lógico (Artefacto B2)

| Regla de transformación aplicada | Caso concreto en CoffeeCol / Tantico Café | Resultado en el Modelo Lógico Relacional (3FN) |
|---|---|---|
| **1. Toda entidad fuerte se transforma en una tabla con su identificador como PK** | Entidades fuertes: `Usuario`, `CategoriaProducto`, `Producto`, `Pedido`, `Recompensa`, `Administrador`. | Tablas `usuario(id_usuario PK)`, `categoria_producto(id_categoria PK)`, `producto(id_producto PK)`, `pedido(id_pedido PK)`, `recompensa(id_recompensa PK)`, `administrador(id_admin PK)`. |
| **2. Relación 1:N (Uno a Muchos): la llave primaria del lado «1» pasa como llave foránea (FK) al lado «Muchos»** | • Una `CategoriaProducto` (1,1) clasifica muchos `Producto` (1,N).<br>• Un `Usuario` (1,1) realiza muchos `Pedido` (0,N).<br>• Una `Recompensa` (0,1) origina muchos canjes en `PuntosHistorial` (0,N). | • `producto.id_categoria` (`FK NOT NULL` → `categoria_producto.id_categoria`, `ON DELETE RESTRICT`).<br>• `pedido.id_usuario` (`FK NOT NULL` → `usuario.id_usuario`, `ON DELETE RESTRICT`).<br>• `puntos_historial.id_recompensa` (`FK NULL` → `recompensa.id_recompensa`, `ON DELETE SET NULL`). |
| **3. Relación N:M (Muchos a Muchos): se crea una tabla intermedia con las PK de ambas entidades como FK y sus atributos propios** | • Un `Pedido` (1,N) incluye varios `Producto` y un `Producto` (0,N) aparece en varios `Pedido`, con `cantidad` y `precio_unitario`.<br>• Un `Usuario` (0,N) marca como favoritos varios `Producto` (0,N), con `fecha_marcado`. | • Tabla intermedia **`pedido_item`**(`id_pedido_item PK`, `id_pedido FK`, `id_producto FK`, `cantidad`, `precio_unitario`) con `UNIQUE(id_pedido, id_producto)`.<br>• Tabla intermedia **`usuario_favorito`**(`id_favorito PK`, `id_usuario FK`, `id_producto FK`, `fecha_marcado`) con `UNIQUE(id_usuario, id_producto)`. |
| **4. Entidad débil y atributo multivaluado (direcciones múltiples de un cliente): tabla aparte con FK y `ON DELETE CASCADE`** | Un `Usuario` puede registrar múltiples direcciones de entrega (`Casa`, `Oficina`, `Finca`), cuya existencia depende del usuario titular. | Tabla **`usuario_direccion`**(`id_direccion PK`, `id_usuario FK NOT NULL` → `usuario.id_usuario ON DELETE CASCADE`, `tipo`, `direccion`, `ciudad`, `departamento`, `es_principal`). |
| **5. Generalización / Herencia (`Usuario` → `ClienteRegistrado` y `Administrador`): una tabla por subtipo concreto** | Aunque `ClienteRegistrado` y `Administrador` comparten el concepto abstracto de `Usuario`, tienen mecanismos de autenticación disjuntos (Firebase UID + puntos vs. login `bcrypt` + bloqueo de intentos) y permisos opuestos. | Se aplica la estrategia **Concrete Table Inheritance (una tabla por subtipo concreto)**: tabla **`usuario`** (clientes con `firebase_uid` y `puntos`) y tabla **`administrador`** (operadores con `usuario_login` y `password_hash`), evitando columnas nulas cruzadas y reforzando el aislamiento de seguridad (`RNF-004`, `RNF-005`). |

---

## 3. Diagrama del Modelo Lógico Relacional (10 Tablas con PK y FK en Mermaid)

```mermaid
erDiagram
    usuario ||--o{ usuario_direccion : "id_usuario (ON DELETE CASCADE)"
    usuario ||--o{ usuario_favorito : "id_usuario (ON DELETE CASCADE)"
    producto ||--o{ usuario_favorito : "id_producto (ON DELETE CASCADE)"
    categoria_producto ||--|{ producto : "id_categoria (ON DELETE RESTRICT)"
    usuario ||--o{ pedido : "id_usuario (ON DELETE RESTRICT)"
    pedido ||--|{ pedido_item : "id_pedido (ON DELETE CASCADE)"
    producto ||--o{ pedido_item : "id_producto (ON DELETE RESTRICT)"
    usuario ||--o{ puntos_historial : "id_usuario (ON DELETE CASCADE)"
    recompensa |o--o{ puntos_historial : "id_recompensa (ON DELETE SET NULL)"

    usuario {
        INTEGER id_usuario PK
        VARCHAR_128 firebase_uid UK "NOT NULL"
        VARCHAR_100 nombre "NOT NULL"
        VARCHAR_150 email UK "NOT NULL"
        VARCHAR_500 foto_url
        DATE fecha_nacimiento
        INTEGER puntos "NOT NULL DEFAULT 0 CHECK >= 0"
        INTEGER anio_bono_cumple
        TIMESTAMP fecha_registro "NOT NULL"
    }

    usuario_direccion {
        INTEGER id_direccion PK
        INTEGER id_usuario FK "NOT NULL"
        VARCHAR_30 tipo "NOT NULL DEFAULT Casa"
        VARCHAR_255 direccion "NOT NULL"
        VARCHAR_100 ciudad "NOT NULL"
        VARCHAR_100 departamento "NOT NULL"
        TINYINT_1 es_principal "NOT NULL DEFAULT 0"
    }

    categoria_producto {
        INTEGER id_categoria PK
        VARCHAR_50 slug UK "NOT NULL"
        VARCHAR_80 nombre "NOT NULL"
        VARCHAR_200 descripcion "NOT NULL"
    }

    producto {
        INTEGER id_producto PK
        INTEGER id_categoria FK "NOT NULL"
        VARCHAR_100 nombre "NOT NULL"
        TEXT descripcion
        DECIMAL_10_2 precio "NOT NULL CHECK > 0"
        DECIMAL_10_2 precio_antes
        DECIMAL_2_1 rating_valor "NOT NULL DEFAULT 5.0 CHECK 0..5"
        INTEGER rating_cantidad "NOT NULL DEFAULT 0"
        VARCHAR_50 unidad "NOT NULL"
        VARCHAR_50 badge
        VARCHAR_255 imagen_url
    }

    usuario_favorito {
        INTEGER id_favorito PK
        INTEGER id_usuario FK "NOT NULL (UK compuesta)"
        INTEGER id_producto FK "NOT NULL (UK compuesta)"
        TIMESTAMP fecha_marcado "NOT NULL"
    }

    pedido {
        INTEGER id_pedido PK
        VARCHAR_25 numero_pedido UK "NOT NULL"
        INTEGER id_usuario FK "NOT NULL"
        VARCHAR_120 nombre_destinatario "NOT NULL"
        VARCHAR_20 telefono_contacto "NOT NULL"
        VARCHAR_100 ciudad_entrega "NOT NULL"
        VARCHAR_255 direccion_entrega "NOT NULL"
        DECIMAL_10_2 subtotal "NOT NULL CHECK >= 0"
        DECIMAL_10_2 costo_envio "NOT NULL CHECK >= 0"
        DECIMAL_10_2 total "NOT NULL CHECK > 0"
        VARCHAR_20 estado "NOT NULL CHECK IN (...)"
        TIMESTAMP fecha_pedido "NOT NULL"
    }

    pedido_item {
        INTEGER id_pedido_item PK
        INTEGER id_pedido FK "NOT NULL (UK compuesta)"
        INTEGER id_producto FK "NOT NULL (UK compuesta)"
        INTEGER cantidad "NOT NULL CHECK > 0"
        DECIMAL_10_2 precio_unitario "NOT NULL CHECK > 0"
    }

    recompensa {
        INTEGER id_recompensa PK
        VARCHAR_40 codigo UK "NOT NULL"
        VARCHAR_100 nombre "NOT NULL"
        INTEGER puntos_requeridos "NOT NULL CHECK > 0"
        VARCHAR_20 prefijo_cupon "NOT NULL"
        VARCHAR_255 descripcion "NOT NULL"
        TINYINT_1 activo "NOT NULL DEFAULT 1"
    }

    puntos_historial {
        INTEGER id_historial PK
        INTEGER id_usuario FK "NOT NULL"
        INTEGER id_recompensa FK "NULL"
        VARCHAR_200 descripcion "NOT NULL"
        INTEGER puntos_variacion "NOT NULL CHECK != 0"
        VARCHAR_30 codigo_cupon
        TIMESTAMP fecha_movimiento "NOT NULL"
    }

    administrador {
        INTEGER id_admin PK
        VARCHAR_50 usuario_login UK "NOT NULL"
        VARCHAR_255 password_hash "NOT NULL"
        INTEGER intentos_fallidos "NOT NULL DEFAULT 0"
        TIMESTAMP fecha_creacion "NOT NULL"
    }
```
