# A5 · Vista de Componentes del Software · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593103 · Criterio 5 (Peso 15)**

La vista de componentes descompone el sistema **CoffeeCol / Tantico Café** en **siete (7) componentes modulares** (superando el mínimo exigible de 5 componentes), especificando para cada uno sus **interfaces provistas**, **interfaces requeridas**, la dirección de sus dependencias, las clases de diseño que agrupa y los requisitos funcionales y no funcionales que atiende.

---

## 1. Diagrama de Componentes con Interfaces Provistas y Requeridas (Mermaid)

```mermaid
flowchart LR
    subgraph Presentacion [Capa de Presentación]
        C1["<<component>>
C1: UI Tienda, Perfil & Admin SPA
(Bootstrap 5.3 + JS ES6+ + Chart.js)"]
    end

    subgraph Logica_Negocio [Capa de Lógica de Negocio - PHP 8.5]
        C2["<<component>>
C2: Componente de Autenticación y JWT
(Provee: IAutorizacion)"]
        C3["<<component>>
C3: Servicio de Catálogo y Anuncios
(Provee: ICatalogo)"]
        C4["<<component>>
C4: Servicio de Pedidos y Checkout
(Provee: IPedidos)"]
        C5["<<component>>
C5: Servicio de Fidelización y Perfil
(Provee: IFidelizacion)"]
        C6["<<component>>
C6: Servicio de Reportes y KPIs
(Provee: IReportes)"]
    end

    subgraph Persistencia [Capa de Acceso a Datos]
        C7["<<component>>
C7: Gestor de Persistencia PDO
(Provee: IDatosPDO)"]
        DB[("MariaDB 10.4
coffeecol 3FN")]
    end

    C1 -- "usa ICatalogo" --> C3
    C1 -- "usa IPedidos" --> C4
    C1 -- "usa IFidelizacion" --> C5
    C1 -- "usa IReportes" --> C6
    C1 -- "usa IAutorizacion" --> C2

    C3 -- "requiere IAutorizacion" --> C2
    C4 -- "requiere IAutorizacion" --> C2
    C4 -- "requiere IFidelizacion" --> C5
    C4 -- "requiere ICatalogo" --> C3
    C5 -- "requiere IAutorizacion" --> C2
    C6 -- "requiere IAutorizacion" --> C2

    C2 -- "requiere IDatosPDO" --> C7
    C3 -- "requiere IDatosPDO" --> C7
    C4 -- "requiere IDatosPDO" --> C7
    C5 -- "requiere IDatosPDO" --> C7
    C6 -- "requiere IDatosPDO" --> C7
    C7 --> DB
```

---

## 2. Tabla de Especificación de Componentes, Interfaces, Clases y Requisitos

| # | Componente | Interfaz(ces) que Provee | Interfaz(ces) que Requiere | Clases / Archivos que Agrupa | Requisitos (RF y RNF) que Atiende |
|---|---|---|---|---|---|
| **C1** | **UI Tienda, Perfil & Admin SPA** | Interfaz visual de usuario en navegador (`HTTP/DOM`) | `ICatalogo`, `IPedidos`, `IFidelizacion`, `IReportes`, `IAutorizacion` | `index.php`, `servicios.php`, `perfilu.php`, `loginu.php`, `admin/dashboard.php`, `js/service.js`, `js/auth.js` | `RF-001` a `RF-005`, `RF-008` a `RF-015`, `RF-017` a `RF-019`, `RF-021`, `RF-030`, `RF-042`, `RF-052`, `RNF-011` a `RNF-013` |
| **C2** | **Componente de Autenticación y Autorización** | **`IAutorizacion`** (`verificarTokenAdmin()`, `verifyFirebaseIdToken()`, `loginAdmin()`) | **`IDatosPDO`**, `IFirebaseCerts` (HTTPS externo) | `Usuario`, `ClienteRegistrado`, `Administrador` (`includes/auth.php`, `includes/auth_helper.php`, `includes/auth_middleware.php`, `includes/guardar_usuario.php`) | `RF-023` a `RF-029`, `RNF-004`, `RNF-005`, `RNF-007`, `RNF-010`, `RNF-014` |
| **C3** | **Servicio de Catálogo y Anuncios** | **`ICatalogo`** (`listarProductos()`, `obtenerPrecioVigente()`, `guardarProducto()`, `gestionarAnuncio()`) | **`IAutorizacion`** (para POST/DELETE), **`IDatosPDO`** | `CategoriaProducto`, `Producto`, `AnuncioPromocional` (`api/products.php`, `api/announcements.php`) | `RF-005`, `RF-006`, `RF-007`, `RF-008`, `RF-016`, `RF-045`, `RF-046`, `RF-047`, `RNF-001` |
| **C4** | **Servicio de Pedidos y Checkout** | **`IPedidos`** (`confirmarPedidoAtomico()`, `listarPedidos()`, `cambiarEstadoPedido()`) | **`IAutorizacion`**, **`ICatalogo`** (recálculo de precios), **`IFidelizacion`** (acreditación de puntos), **`IDatosPDO`** | `CheckoutFacade`, `Pedido`, `DetallePedido`, `IEstrategiaEnvio`, `EnvioEstandar`, `EnvioGratuitoMayor150k` (`api/orders.php`) | `RF-014`, `RF-017` a `RF-022`, `RF-032`, `RF-048`, `RF-049`, `RNF-006`, `RNF-015` |
| **C5** | **Servicio de Fidelización, Perfil y Favoritos** | **`IFidelizacion`** (`acreditarPuntosPorCompra()`, `canjearRecompensa()`, `reclamarBonoCumpleanos()`, `gestionarDirecciones()`, `gestionarFavoritos()`) | **`IAutorizacion`**, **`IDatosPDO`** | `ServicioFidelizacion`, `Recompensa`, `MovimientoPuntos`, `DireccionEntrega` (`api/recompensas.php`, `api/perfil.php`, `api/direcciones.php`, `api/favoritos.php`, `api/clientes.php`) | `RF-030` a `RF-042`, `RF-050`, `RNF-015`, `RNF-021` |
| **C6** | **Servicio de Reportes y Analítica KPI** | **`IReportes`** (`calcularKpis()`, `obtenerSeriesGraficos()`, `exportarCsv()`) | **`IAutorizacion`** (exclusivo rol Admin), **`IDatosPDO`** | `GeneradorReportes` (`api/reports.php`, `includes/pdf.php`) | `RF-051`, `RF-052`, `RF-053`, `RF-054`, `RNF-003` |
| **C7** | **Gestor de Persistencia Unificado PDO** | **`IDatosPDO`** (`getPdo()`, `iniciarTransaccion()`, `confirmarTransaccion()`, `revertirTransaccion()`) | Conector nativo TCP 3306 de MariaDB y variables `.env` | `ConexionPdo` (*Singleton* en `includes/auth_helper.php` y `.env`) | `RNF-009`, `RNF-015`, `RNF-016`, `RNF-020` |
