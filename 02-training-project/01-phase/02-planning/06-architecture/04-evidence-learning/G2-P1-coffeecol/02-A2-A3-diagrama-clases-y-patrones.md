# A2 y A3 · Diagrama de Clases de Diseño Orientado a Objetos y Patrones GoF · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593103 · Criterios 2 (Peso 25) y 3 (Peso 15)**

Este artefacto refactoriza la lógica procedural del repositorio `estiben08/cafe` (`api/orders.php`, `api/recompensas.php`, `api/products.php`, `includes/auth_helper.php`, `includes/auth.php`) hacia un **diseño orientado a objetos de alta cohesión y bajo acoplamiento** compuesto por **12 clases/interfaces de diseño**.

---

## 1. Cumplimiento de Reglas de Diseño Orientado a Objetos (Criterio 2)

1. **12 clases e interfaces con atributos tipados, visibilidad (`-` privado, `#` protegido, `+` público) y métodos con parámetros y tipos de retorno** (superando el mínimo de 8 clases).
2. **Separación estricta de responsabilidades (Regla 5 de la sección 1.2 de `Rubricas_G2.md`):** Ninguna clase mezcla interfaz de usuario, lógica de negocio, persistencia, cobro/envío, notificaciones o reportes:
   - *Entidades de Dominio/Negocio:* `Usuario`, `ClienteRegistrado`, `Administrador`, `Producto`, `Pedido`, `DetallePedido`, `Recompensa`.
   - *Cálculo desacoplado (Strategy):* `IEstrategiaEnvio`, `EnvioEstandar`, `EnvioGratuitoMayor150k`.
   - *Coordinación de caso de uso (Facade):* `CheckoutFacade`, `ServicioFidelizacion`.
   - *Infraestructura de Persistencia (Singleton / PDO):* `ConexionPdo`.
3. **Relaciones UML usadas con criterio:**
   - **Herencia («es un»):** `ClienteRegistrado` y `Administrador` heredan de la clase abstracta `Usuario`.
   - **Interfaz y Polimorfismo (≥ 2 implementaciones):** La interfaz `IEstrategiaEnvio` es implementada por `EnvioEstandar` y `EnvioGratuitoMayor150k` (`Pedido` invoca `calcularEnvio(subtotal)` polimórficamente sin usar condicionales acoplados).
   - **Composición («es parte esencial de», rombo negro `*--`):** `Pedido` **"1" \*-- "1..\*"** `DetallePedido` (las líneas de un pedido nacen y mueren con su pedido padre).
   - **Agregación («agrupa / cataloga», rombo blanco `o--`):** `CategoriaProducto` **"1" o-- "0..\*"** `Producto` (un producto pertenece a una categoría, pero su ciclo de vida es independiente).
   - **Multiplicidades declaradas en los dos extremos** de todas las asociaciones.

---

## 2. Diagrama de Clases de Diseño (Mermaid)

```mermaid
classDiagram
    class Usuario {
        <<abstract>>
        #idUsuario: int
        #nombre: string
        #email: string
        #fechaRegistro: DateTime
        +getIdUsuario() int
        +getEmail() string
        +validarCredencial(token: string)* bool
    }

    class ClienteRegistrado {
        -firebaseUid: string
        -fechaNacimiento: Date
        -puntosAcumulados: int
        -anioBonoCumpleanos: int
        +calcularNivelFidelizacion() string
        +acreditarPuntos(puntos: int) void
        +descontarPuntos(puntos: int) bool
        +esElegibleBonoCumpleanos(anioActual: int) bool
        +validarCredencial(token: string) bool
    }

    class Administrador {
        -usuarioLogin: string
        -passwordHash: string
        -intentosFallidos: int
        -ultimoIntento: int
        +verificarPasswordBcrypt(clavePlana: string) bool
        +estaBloqueadoPorIntentos() bool
        +emitirTokenJwt(secreto: string) string
        +validarCredencial(token: string) bool
    }

    class CategoriaProducto {
        -idCategoria: int
        -slug: string
        -nombre: string
        -descripcion: string
        +listarProductosActivos() Producto[]
    }

    class Producto {
        -idProducto: int
        -idCategoria: int
        -nombre: string
        -descripcion: string
        -precio: float
        -precioAntes: float
        -ratingValor: float
        -unidad: string
        -imagenUrl: string
        +obtenerPrecioVigente() float
        +tieneDescuentoActivo() bool
    }

    class Pedido {
        -idPedido: int
        -numeroPedido: string
        -idUsuario: int
        -fechaCreacion: DateTime
        -subtotal: float
        -costoEnvio: float
        -total: float
        -estado: string
        -direccionEntrega: string
        +agregarDetalle(prod: Producto, cant: int) void
        +recalcularTotales(estrategia: IEstrategiaEnvio) float
        +cambiarEstado(nuevoEstado: string) bool
    }

    class DetallePedido {
        -idDetalle: int
        -idPedido: int
        -idProducto: int
        -cantidad: int
        -precioUnitario: float
        +calcularSubtotalLinea() float
    }

    class Recompensa {
        -idRecompensa: int
        -codigo: string
        -nombre: string
        -puntosRequeridos: int
        -prefijoCupon: string
        +esDesbloqueablePor(puntosCliente: int) bool
        +generarCodigoCupon() string
    }

    class IEstrategiaEnvio {
        <<interface>>
        +calcularCostoEnvio(subtotalCOP: float) float
    }

    class EnvioEstandar {
        -tarifaBaseCOP: float = 12000.0
        +calcularCostoEnvio(subtotalCOP: float) float
    }

    class EnvioGratuitoMayor150k {
        -umbralGratisCOP: float = 150000.0
        +calcularCostoEnvio(subtotalCOP: float) float
    }

    class ServicioFidelizacion {
        -factorConversionCOP: int = 1000
        +calcularPuntosPorCompra(totalCOP: float) int
        +procesarCanjeRecompensa(cliente: ClienteRegistrado, rec: Recompensa) string
        +aplicarBonoCumpleanos(cliente: ClienteRegistrado) int
    }

    class CheckoutFacade {
        -estrategiaEnvio: IEstrategiaEnvio
        -servicioFidelizacion: ServicioFidelizacion
        +confirmarPedidoAtomico(cliente: ClienteRegistrado, items: array, direccion: string) Pedido
    }

    class ConexionPdo {
        <<Singleton>>
        -instancia: ConexionPdo$
        -pdo: PDO
        -ConexionPdo()
        +obtenerInstancia()$ ConexionPdo
        +getPdo() PDO
        +iniciarTransaccion() void
        +confirmarTransaccion() void
        +revertirTransaccion() void
    }

    %% Herencia
    Usuario <|-- ClienteRegistrado
    Usuario <|-- Administrador

    %% Composición y Agregación
    Pedido "1" *-- "1..*" DetallePedido : compone >
    CategoriaProducto "1" o-- "0..*" Producto : agrupa >

    %% Asociaciones con multiplicidad
    ClienteRegistrado "1" --> "0..*" Pedido : realiza >
    DetallePedido "0..*" --> "1" Producto : referencia >
    ClienteRegistrado "0..*" --> "0..*" Recompensa : redime >
    ServicioFidelizacion "1" --> "0..*" Recompensa : valida >

    %% Polimorfismo Strategy
    IEstrategiaEnvio <|.. EnvioEstandar : implementa
    IEstrategiaEnvio <|.. EnvioGratuitoMayor150k : implementa
    Pedido ..> IEstrategiaEnvio : usa polimórficamente >

    %% Facade y Singleton
    CheckoutFacade "1" --> "1" IEstrategiaEnvio : selecciona >
    CheckoutFacade "1" --> "1" ServicioFidelizacion : coordina >
    CheckoutFacade "1" --> "0..*" Pedido : crea >
    CheckoutFacade ..> ConexionPdo : gestiona transacción >
    ServicioFidelizacion ..> ConexionPdo : persiste historial >
```

---

## 3. Patrones de Diseño GoF Aplicados al Caso (Artefacto A3 · Criterio 3)

Se aplican **tres (3) patrones de diseño GoF distintos** (dos de ellos diferentes de Singleton: **Strategy** y **Facade**, más **Singleton**), reflejados directamente en el diagrama de clases y justificados frente a problemas reales del código de `estiben08/cafe`:

| Patrón GoF (Categoría) | Problema concreto del caso CoffeeCol (`estiben08/cafe`) | Por qué se eligió este patrón | Clases del diagrama que lo implementan | Qué mejora en mantenibilidad y principios SOLID |
|---|---|---|---|---|
| **1. Strategy / Estrategia** *(Comportamiento)* | En el sistema existen múltiples reglas para liquidar el costo de envío de un pedido (`RF-014`: tarifa estándar de $12.000 COP, envío gratuito si el subtotal supera $150.000 COP, o envío bonificado por cupón del Club Tantico). Si estas reglas se codifican con bloques `if/else` rígidos dentro de `Pedido` o de `orders.php`, cada nueva tarifa regional en el Huila obliga a modificar la clase `Pedido`. | **Strategy** encapsula cada regla de liquidación de transporte en una clase separada detrás de una interfaz común (`IEstrategiaEnvio`). `Pedido.recalcularTotales()` recibe la interfaz y ejecuta `calcularCostoEnvio(subtotalCOP)` mediante **polimorfismo**. | • Interfaz: `IEstrategiaEnvio`<br>• Implementación 1: `EnvioEstandar`<br>• Implementación 2: `EnvioGratuitoMayor150k`<br>• Contexto cliente: `Pedido` y `CheckoutFacade` | Cumple el **Principio Abierto/Cerrado (OCP)** y de **Responsabilidad Única (SRP)**: se pueden agregar nuevas tarifas (p. ej. `EnvioExpressNeiva` o `EnvioRecogidaEnTienda`) creando una nueva clase sin tocar una sola línea de `Pedido`. |
| **2. Facade / Fachada** *(Estructural)* | En `api/orders.php` (líneas 278–342), confirmar un pedido en el checkout exige coordinar 5 subsistemas distintos dentro de una misma transacción (`RNF-015`): (1) consultar precios reales de `Producto` (`RNF-006`), (2) calcular el envío con `IEstrategiaEnvio`, (3) insertar cabecera y líneas en `Pedido` y `DetallePedido`, (4) calcular y acreditar puntos en `ServicioFidelizacion` (`procesarPuntosPorPedido`) y (5) hacer `commit` o `rollBack` en `ConexionPdo`. Acoplar al controlador HTTP con esos 5 objetos genera código frágil y difícil de probar. | **Facade** provee un punto de entrada único de alto nivel (`CheckoutFacade.confirmarPedidoAtomico()`) que orquesta internamente el orden exacto de validación, recálculo en servidor, persistencia transaccional y acreditación de puntos. | • Fachada: `CheckoutFacade`<br>• Subsistemas coordinados: `Pedido`, `DetallePedido`, `Producto`, `IEstrategiaEnvio`, `ServicioFidelizacion` y `ConexionPdo` | Reduce drásticamente el **acoplamiento** entre la capa de controladores REST y las clases de dominio, garantiza que nunca se registre un pedido sin recalcular precios ni acreditar puntos, y centraliza el manejo de `rollBack` transaccional. |
| **3. Singleton** *(Creacional — Complementario)* | En el código original convivían múltiples conexiones manuales (`new mysqli(...)` en `products.php` y `config.php`, y `new PDO(...)` en `reports.php` y `auth_helper.php`), abriendo conexiones redundantes a MariaDB por petición y dificultando compartir la misma transacción ACID entre `orders.php` y `procesarPuntosPorPedido()`. | **Singleton** (inspirado en `getCafePdo()` de `includes/auth_helper.php`) garantiza que exista una única instancia compartida de la conexión `PDO` durante el ciclo de vida de la petición HTTP. | • Clase Singleton: `ConexionPdo` (constructor privado `-ConexionPdo()`, atributo estático `-instancia` y método estático `+obtenerInstancia()`) | Unifica el acceso a datos en `PDO` (`RNF-016`), evita fugas de conexiones en MariaDB y asegura que `CheckoutFacade` y `ServicioFidelizacion` operen exactamente sobre la misma transacción activa. |

---

## 4. Trazabilidad de Clases a Requisitos del SRS

Cada una de las 12 clases/interfaces del diagrama responde a requisitos específicos del SRS (cero clases huérfanas):
- `Usuario`, `ClienteRegistrado`, `Administrador` → `RF-023` a `RF-031`, `RNF-004`, `RNF-005`.
- `CategoriaProducto`, `Producto` → `RF-006` a `RF-008`, `RF-045` a `RF-047`, `RNF-001`.
- `Pedido`, `DetallePedido` → `RF-011` a `RF-022`, `RF-048`, `RF-049`, `RNF-006`.
- `IEstrategiaEnvio`, `EnvioEstandar`, `EnvioGratuitoMayor150k` → `RF-014`, `RNF-006`.
- `Recompensa`, `ServicioFidelizacion` → `RF-038` a `RF-042`, `RF-050`.
- `CheckoutFacade`, `ConexionPdo` → `RF-020`, `RNF-006`, `RNF-015`, `RNF-016`.
