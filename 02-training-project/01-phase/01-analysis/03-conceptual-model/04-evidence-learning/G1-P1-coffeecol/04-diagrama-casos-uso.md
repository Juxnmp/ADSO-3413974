# Diagrama de Casos de Uso UML y Justificación de Relaciones · CoffeeCol / Tantico Café

Este documento acompaña la fuente editable (`04-diagrama-casos-uso.drawio`) y la imagen vectorial exportada (`04-diagrama-casos-uso.svg`) del Diagrama de Casos de Uso UML del sistema **CoffeeCol / Tantico Café**, elaborado conforme al criterio C4 y a la sección 7 (criterios de arbitraje) de `Rubricas_G1.md`.

## 1. Cumplimiento de estándares UML y mínimos del criterio C4

1. **Frontera del sistema explícita:** Rectángulo rotulado `Sistema Web CoffeeCol / Tantico Café (E-Commerce & Fidelización)` que encierra la totalidad de los casos de uso.
2. **Actores fuera de la frontera:**
   - **3 Actores Primarios (iniciadores):** `Visitante`, `Cliente Registrado` (hereda de `Visitante`) y `Administrador`.
   - **1 Actor Secundario (sistema externo):** `Servicio Google Firebase Auth` (participa en la validación de identidad OAuth 2.0 / Magic Link durante `CU-01`).
3. **15 Casos de Uso con nombres en formato «Verbo + Objeto»:** 12 casos de uso principales iniciados por actores (`CU-01` a `CU-12`), 1 subfunción obligatoria incluida (`CU-13`) y 2 flujos condicionales de extensión (`CU-14` y `CU-15`).
4. **Agrupación correcta de CRUD (Regla de arbitraje 1):** En lugar de fragmentar «Crear producto», «Listar productos», «Actualizar producto» y «Eliminar producto» en 4 burbujas separadas, se agrupan en el objetivo del actor **`CU-10 Gestionar catálogo de productos y anuncios`**, y de igual forma **`CU-07 Gestionar direcciones y productos favoritos`** y **`CU-11 Gestionar estado de pedidos y clientes`**.

---

## 2. Justificación línea por línea de cada relación especial (Regla de arbitraje 2)

| Tipo de relación UML | Elemento origen → Elemento destino (dirección de la flecha) | Punto de extensión / Condición (si aplica) | Justificación de negocio y criterio UML (1 línea) |
|---|---|---|---|
| **Generalización (Herencia de actor)** | `Cliente Registrado` **──▷** `Visitante` | N/A | Todo `Cliente Registrado` es un `Visitante` autenticado que conserva las capacidades públicas (`CU-02`, `CU-04`, `CU-08`) y suma casos exclusivos de compra y fidelización (`CU-03`, `CU-05`, `CU-06`, `CU-07`). |
| **`<<include>>` (Inclusión obligatoria 1)** | `CU-03 Realizar checkout de pedido` **- - ->** `CU-13 Verificar sesión y recalcular total de orden` | N/A (Se ejecuta **siempre**) | Por seguridad (`RNF-006` y `RNF-015`), cada vez que se procesa el checkout el sistema **siempre** debe verificar la sesión y recalcular en el servidor el subtotal, envío y puntos antes de confirmar el pedido. |
| **`<<include>>` (Inclusión obligatoria 2)** | `CU-10 Gestionar catálogo de productos y anuncios` **- - ->** `CU-09 Autenticar administrador del sistema` | N/A (Se ejecuta **siempre**) | Toda operación de escritura sobre el catálogo o los anuncios (`POST/DELETE` en `products.php` y `announcements.php`) incluye obligatoriamente la validación del token JWT HS256 (`RNF-004`). |
| **`<<include>>` (Inclusión obligatoria 3)** | `CU-11 Gestionar estado de pedidos y clientes` **- - ->** `CU-09 Autenticar administrador del sistema` | N/A (Se ejecuta **siempre**) | La consulta de datos personales de clientes y el cambio de estado de pedidos (`PATCH orders.php`) requieren siempre verificar la firma vigente del JWT de administrador. |
| **`<<extend>>` (Extensión condicional 1)** | `CU-14 Reclamar bono anual de cumpleaños` **- - ->** `CU-06 Consultar perfil, historial y puntos` | **Punto de extensión:** `PE-01: Mes de cumpleaños activo` · **Condición:** `[fecha actual coincide con mes/día de nacimiento y puntos_cumple_otorgados != año actual]` | Es un comportamiento **opcional y condicional** (`RF-039`): el cliente puede consultar su perfil normalmente (`CU-06`) sin que ocurra el bono; solo cuando se cumple la condición anual de cumpleaños se extiende el caso para acreditar +100 puntos. |
| **`<<extend>>` (Extensión condicional 2)** | `CU-15 Aplicar cupón de recompensa en pedido` **- - ->** `CU-03 Realizar checkout de pedido` | **Punto de extensión:** `PE-02: Ingreso de cupón Tantico` · **Condición:** `[cliente posee cupón vigente TAN-DESC10 / TAN-CAFE / TAN-KIT y lo digita en el checkout]` | Es un flujo **opcional** (`RF-041`): el checkout (`CU-03`) se completa exitosamente sin cupón, pero si el cliente ingresó un código canjeado en `recompensas.php`, este caso extiende el cálculo para descontar el beneficio. |

---

## 3. Representación en Mermaid (Fuente reproducible adicional)

```mermaid
flowchart LR
    subgraph Actores_Primarios [Actores Primarios]
        V([Visitante])
        CR([Cliente Registrado])
        AD([Administrador])
    end

    subgraph Sistema_CoffeeCol [Sistema Web CoffeeCol / Tantico Café]
        CU01([CU-01 Autenticar usuario cliente])
        CU02([CU-02 Explorar y filtrar catálogo de productos])
        CU03([CU-03 Realizar checkout de pedido
PE-02: Ingreso de cupón Tantico])
        CU04([CU-04 Gestionar carrito de compras])
        CU05([CU-05 Canjear recompensa de fidelización])
        CU06([CU-06 Consultar perfil, historial y puntos
PE-01: Mes de cumpleaños activo])
        CU07([CU-07 Gestionar direcciones y productos favoritos])
        CU08([CU-08 Enviar solicitud de contacto comercial])
        CU09([CU-09 Autenticar administrador del sistema])
        CU10([CU-10 Gestionar catálogo de productos y anuncios])
        CU11([CU-11 Gestionar estado de pedidos y clientes])
        CU12([CU-12 Consultar y exportar reportes analíticos])
        CU13([CU-13 Verificar sesión y recalcular total de orden])
        CU14([CU-14 Reclamar bono anual de cumpleaños])
        CU15([CU-15 Aplicar cupón de recompensa en pedido])
    end

    subgraph Actores_Secundarios [Actores Secundarios]
        FB([Servicio Google Firebase Auth])
    end

    %% Herencia de actores
    CR -->|Generalización| V

    %% Asociaciones Visitante
    V --- CU01
    V --- CU02
    V --- CU04
    V --- CU08

    %% Asociaciones Cliente Registrado
    CR --- CU03
    CR --- CU05
    CR --- CU06
    CR --- CU07

    %% Asociaciones Administrador
    AD --- CU09
    AD --- CU10
    AD --- CU11
    AD --- CU12

    %% Actor secundario
    CU01 --- FB

    %% Relaciones include (flecha desde caso base hacia caso incluido)
    CU03 -.->|"<<include>>"| CU13
    CU10 -.->|"<<include>>"| CU09
    CU11 -.->|"<<include>>"| CU09

    %% Relaciones extend (flecha desde caso extensor hacia caso base)
    CU14 -.->|"<<extend>>
[cumpleaños sin bono en el año]"| CU06
    CU15 -.->|"<<extend>>
[cliente ingresa cupón válido]"| CU03
```
