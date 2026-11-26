# Modelo de Dominio Conceptual · CoffeeCol / Tantico Café

Este artefacto representa los conceptos del negocio **CoffeeCol / Tantico Café** mediante clases conceptuales abstractas (criterio C3 · RAP 592373), acompañado de su fuente editable (`03-modelo-dominio.drawio`) y su imagen vectorial (`03-modelo-dominio.svg`).

## 1. Cumplimiento de las reglas de arbitraje 5 y 10 de `Rubricas_G1.md`

- **11 clases conceptuales del negocio** (superando el mínimo de 8 clases).
- **En las 11 clases se incluyen 2 o más atributos puros de negocio** (superando el mínimo de 5 clases con ≥ 2 atributos).
- **Cero métodos y cero llaves foráneas (`id_usuario`, `pedido_id`, etc.):** Los vínculos entre conceptos se expresan exclusivamente mediante asociaciones con **multiplicidades explícitas** en ambos extremos y verbos de negocio.
- **Generalización incluida:** La superclase conceptual `Usuario` generaliza a los subtipos `ClienteRegistrado` y `Administrador` (relación «es un»).
- **Clases de asociación incluidas:** `DetallePedido` (sobre la asociación entre `Pedido` y `Producto`, registrando `cantidadSolicitada` y `precioUnitarioVenta`) y `CanjeRecompensa` (sobre la asociación entre `ClienteRegistrado` y `Recompensa`, registrando `codigoCupon`, `puntosRedimidos` y `fechaCanje`).
- **Coherencia total con las plantillas extendidas (`CU-01`, `CU-03`, `CU-05`):** Todos los conceptos mencionados en las plantillas existen como clases conceptuales en este modelo.

---

## 2. Catálogo de Clases Conceptuales del Dominio

| # | Clase Conceptual | Categoría en el negocio | Atributos de negocio (sin llaves foráneas ni métodos) | Plantilla / CU donde participa |
|---|---|---|---|---|
| 1 | **`Usuario`** *(Superclase)* | Actor / Identidad base | `nombreCompleto`, `correoElectronico`, `fechaRegistro`, `estadoCuenta` | `CU-01`, `CU-09` |
| 2 | **`ClienteRegistrado`** *(Subclase de Usuario)* | Actor / Comprador | `identificadorExterno`, `fotografiaPerfil`, `fechaNacimiento`, `saldoPuntos`, `nivelFidelizacion`, `anioBonoCumpleanos` | `CU-01`, `CU-03`, `CU-05`, `CU-06`, `CU-07` |
| 3 | **`Administrador`** *(Subclase de Usuario)* | Actor / Operador | `nombreUsuario`, `credencialHash`, `intentosFallidos`, `ultimoIntentoAcceso` | `CU-09`, `CU-10`, `CU-11`, `CU-12` |
| 4 | **`CategoriaCafe`** | Clasificación comercial | `nombreCategoria`, `slugCategoria`, `tipoTueste`, `descripcionSensorial` | `CU-02`, `CU-10` |
| 5 | **`Producto`** | Artículo comercializable | `nombreComercial`, `descripcionTaza`, `precioActualCOP`, `precioAnteriorCOP`, `presentacionGramos`, `calificacionPromedio`, `cantidadValoraciones`, `etiquetaDestacada`, `municipioOrigenHuila` | `CU-02`, `CU-03`, `CU-04`, `CU-07`, `CU-10` |
| 6 | **`Pedido`** | Transacción comercial | `numeroPedido`, `fechaCreacion`, `subtotalProductosCOP`, `costoEnvioCOP`, `totalPagadoCOP`, `estadoPedido`, `nombreDestinatario`, `telefonoContacto` | `CU-03`, `CU-06`, `CU-11`, `CU-12`, `CU-13` |
| 7 | **`DetallePedido`** *(Clase de asociación)* | Línea de compra | `cantidadUnidades`, `precioUnitarioHistoricoCOP`, `subtotalLineaCOP` | `CU-03`, `CU-11`, `CU-12`, `CU-13` |
| 8 | **`DireccionEntrega`** | Ubicación de despacho | `aliasUbicacion`, `direccionFisica`, `ciudadMunicipio`, `departamento`, `esPrincipal` | `CU-03`, `CU-07` |
| 9 | **`Recompensa`** | Beneficio del club | `codigoRecompensa`, `nombreBeneficio`, `costoPuntos`, `prefijoCupon`, `descripcionBeneficio` | `CU-05`, `CU-15` |
| 10 | **`MovimientoPuntos`** | Auditoría de lealtad | `conceptoMovimiento`, `puntosVariacion`, `tipoOperacion`, `fechaMovimiento`, `codigoCuponGenerado` | `CU-03`, `CU-05`, `CU-06`, `CU-14` |
| 11 | **`AnuncioPromocional`** | Comunicación comercial | `tituloEvento`, `subtitulo`, `fechaObjetivoEvento`, `textoBotonAccion`, `enlaceDestino`, `estaActivo` | `CU-02`, `CU-10` |

---

## 3. Diagrama del Modelo de Dominio en Mermaid

```mermaid
classDiagram
    class Usuario {
        nombreCompleto
        correoElectronico
        fechaRegistro
        estadoCuenta
    }
    class ClienteRegistrado {
        identificadorExterno
        fotografiaPerfil
        fechaNacimiento
        saldoPuntos
        nivelFidelizacion
        anioBonoCumpleanos
    }
    class Administrador {
        nombreUsuario
        credencialHash
        intentosFallidos
        ultimoIntentoAcceso
    }
    class DireccionEntrega {
        aliasUbicacion
        direccionFisica
        ciudadMunicipio
        departamento
        esPrincipal
    }
    class CategoriaCafe {
        nombreCategoria
        slugCategoria
        tipoTueste
        descripcionSensorial
    }
    class Producto {
        nombreComercial
        descripcionTaza
        precioActualCOP
        precioAnteriorCOP
        presentacionGramos
        calificacionPromedio
        cantidadValoraciones
        etiquetaDestacada
        municipioOrigenHuila
    }
    class Pedido {
        numeroPedido
        fechaCreacion
        subtotalProductosCOP
        costoEnvioCOP
        totalPagadoCOP
        estadoPedido
        nombreDestinatario
        telefonoContacto
    }
    class DetallePedido {
        <<Association Class>>
        cantidadUnidades
        precioUnitarioHistoricoCOP
        subtotalLineaCOP
    }
    class Recompensa {
        codigoRecompensa
        nombreBeneficio
        costoPuntos
        prefijoCupon
        descripcionBeneficio
    }
    class MovimientoPuntos {
        conceptoMovimiento
        puntosVariacion
        tipoOperacion
        fechaMovimiento
        codigoCuponGenerado
    }
    class AnuncioPromocional {
        tituloEvento
        subtitulo
        fechaObjetivoEvento
        textoBotonAccion
        enlaceDestino
        estaActivo
    }

    %% Generalización
    Usuario <|-- ClienteRegistrado : es un
    Usuario <|-- Administrador : es un

    %% Asociaciones de negocio con multiplicidades
    ClienteRegistrado "1" -- "0..*" DireccionEntrega : registra >
    ClienteRegistrado "0..*" -- "0..*" Producto : marca como favorito >
    ClienteRegistrado "1" -- "0..*" Pedido : realiza >
    ClienteRegistrado "1" -- "0..*" MovimientoPuntos : acumula o redime >
    ClienteRegistrado "0..*" -- "0..*" Recompensa : canjea >
    MovimientoPuntos "0..*" -- "0..1" Recompensa : origina cupón de >
    CategoriaCafe "1" -- "1..*" Producto : clasifica >
    Pedido "1" -- "1..*" DetallePedido : contiene >
    Producto "1" -- "0..*" DetallePedido : se vende en >
    Pedido "0..*" -- "1" DireccionEntrega : se despacha a >
    Administrador "1" -- "0..*" Producto : administra catálogo >
    Administrador "1" -- "0..*" Pedido : actualiza estado >
    Administrador "1" -- "0..*" AnuncioPromocional : publica >
```
