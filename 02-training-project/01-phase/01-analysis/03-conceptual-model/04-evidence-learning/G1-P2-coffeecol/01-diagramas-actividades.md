# Diagramas de Actividades UML con Calles y Guardas · CoffeeCol / Tantico Café

Este documento presenta los **dos (2) diagramas de actividades UML** de casos de uso críticos del sistema **CoffeeCol / Tantico Café** (criterio C1 · RAP 592373), acompañados de su fuente editable (`01-diagramas-actividades.drawio`) y sus imágenes vectoriales exportadas (`01-actividad-checkout-cu03.svg` y `01-actividad-canje-puntos-cu05.svg`).

Cada diagrama cuenta con:
1. Nodo de **inicio** y nodo(s) de **fin** de actividad.
2. **Calles (*swimlanes*) por actor/responsable** del proceso.
3. **Decisiones con guardas explícitas entre corchetes `[...]`** que cubren todas las salidas posibles.
4. **Coherencia exacta 1 a 1 con las plantillas extendidas** del archivo `02-plantillas-casos-uso-extendidas.md`: toda rama alterna o de excepción del diagrama aparece con el mismo código (`3a`, `4a`, `4b`, `5b`) en la plantilla extendida del mismo caso de uso.
5. **Bifurcación (*fork*) y unión (*join*) de concurrencia:** explícitamente modeladas cuando dos acciones de negocio se ejecutan en paralelo antes de consolidar la confirmación final.

---

## 1. Diagrama de Actividades 1: `CU-03 Realizar checkout de pedido`

- **Imagen vectorial:** [`01-actividad-checkout-cu03.svg`](./01-actividad-checkout-cu03.svg)
- **Calles (*Swimlanes*):** `Cliente Registrado` | `Sistema Web CoffeeCol (Gestión de Pedidos)` | `Motor de Fidelización Tantico`
- **Concurrencia (Bifurcación y Unión):** Una vez confirmado el registro del pedido (paso 6), se ejecuta una **barra de bifurcación (*Fork*)** que dispara en paralelo: (a) la acreditación de puntos de fidelización (1 punto por cada $1.000 COP comprados) junto con su movimiento en el historial, y (b) la generación del comprobante con número oficial de orden y limpieza del carrito; ambas ramas convergen en la **barra de unión (*Join*)** antes de mostrar la confirmación al cliente.

```mermaid
flowchart TD
    subgraph Calle_Cliente [Calle 1: Cliente Registrado]
        A0((Inicio)) --> A1[1. Solicitar apertura del checkout desde el carrito]
        A3[3. Diligenciar datos de destinatario, ciudad y dirección de entrega]
        A3a[3a. Flujo alterno: Seleccionar dirección guardada o ingresar cupón de recompensa]
        A5[5. Revisar resumen verificado y confirmar orden de compra]
        A8[8. Visualizar confirmación de pedido y puntos Tantico acreditados] --> A9(((Fin exitoso)))
    end

    subgraph Calle_Sistema [Calle 2: Sistema Web CoffeeCol]
        A2[2. Verificar sesión activa y disponibilidad de productos del carrito]
        D1{¿Carrito con productos vigentes?}
        E2b[2b. Excepción: Informar producto no disponible y remover ítem huérfano] --> EF1(((Fin por excepción)))
        D2{¿Cliente aplica cupón o dirección guardada?}
        A4[4. Validar campos obligatorios y recalcular subtotal de productos]
        D3{¿Datos de entrega válidos?}
        E4b[4b. Excepción: Resaltar campos con formato inválido y solicitar corrección]
        D4{¿Subtotal supera $150.000 COP?}
        A4_gratis[4a. Flujo alterno: Asignar tarifa de envío gratuita $0 COP]
        A4_estandar[Asignar tarifa de envío estándar $12.000 COP]
        A6[6. Registrar pedido en estado Pendiente y asignar código único de orden]
        D5{¿Registro transaccional exitoso?}
        E6b[6b. Excepción: Revertir operación, conservar carrito e informar fallo] --> EF2(((Fin por excepción)))
        FORK[=== Barra de Bifurcación Concurrente ===]
        A7_ord[7a. Vaciar carrito de compras y preparar resumen de orden]
        JOIN[=== Barra de Unión Concurrente ===]
    end

    subgraph Calle_Fidelizacion [Calle 3: Motor de Fidelización Tantico]
        A7_pts[7b. Calcular puntos ganados 1 pto / $1.000 COP, actualizar saldo y nivel]
    end

    A1 --> A2 --> D1
    D1 -- "[carrito sin productos vigentes]" --> E2b
    D1 -- "[carrito con productos vigentes]" --> D2
    D2 -- "[cliente usa dirección guardada o cupón válido]" --> A3a --> A4
    D2 -- "[cliente digita datos estándar sin cupón]" --> A3 --> A4
    A4 --> D3
    D3 -- "[datos incompletos o correo/teléfono inválido]" --> E4b --> A3
    D3 -- "[datos de entrega válidos]" --> D4
    D4 -- "[subtotal > $150.000 COP]" --> A4_gratis --> A5
    D4 -- "[subtotal <= $150.000 COP]" --> A4_estandar --> A5
    A5 --> A6 --> D5
    D5 -- "[falla al registrar pedido]" --> E6b
    D5 -- "[pedido registrado con éxito]" --> FORK
    FORK --> A7_ord --> JOIN
    FORK --> A7_pts --> JOIN
    JOIN --> A8
```

---

## 2. Diagrama de Actividades 2: `CU-05 Canjear recompensa de fidelización`

- **Imagen vectorial:** [`01-actividad-canje-puntos-cu05.svg`](./01-actividad-canje-puntos-cu05.svg)
- **Calles (*Swimlanes*):** `Cliente Registrado` | `Sistema Web CoffeeCol (Módulo de Fidelización)`
- **Concurrencia (Bifurcación y Unión):** Tras descontar el saldo de puntos del cliente (paso 5), una **barra de bifurcación (*Fork*)** ejecuta concurrentemente: (a) la emisión del código único de cupón de recompensa y (b) el registro del movimiento negativo en el historial de puntos y recálculo del nivel de fidelización (*Espresso, Plata u Oro*), convergiendo en la **barra de unión (*Join*)** antes de entregar el cupón al cliente.

```mermaid
flowchart TD
    subgraph Calle_Cliente_2 [Calle 1: Cliente Registrado]
        B0((Inicio)) --> B1[1. Acceder al catálogo de recompensas del Club de Puntos Tantico]
        B3[3. Seleccionar recompensa deseada: Descuento 10%, Café Gratis o Kit Premium]
        B3a[3a. Flujo alterno: Reclamar primero bono anual de cumpleaños +100 puntos]
        B7[7. Recibir código de cupón canjeado y visualizar nuevo saldo de puntos] --> B8(((Fin exitoso)))
    end

    subgraph Calle_Sistema_2 [Calle 2: Sistema Web CoffeeCol - Fidelización]
        B2[2. Consultar saldo actual de puntos, nivel del cliente y catálogo de recompensas]
        D20{¿Cumpleaños activo sin bono en el año?}
        B4[4. Verificar si el saldo de puntos cubre el costo de la recompensa elegida]
        D21{¿Saldo de puntos >= costo de recompensa?}
        E4b[4b. Excepción: Informar puntos faltantes y mantener saldo sin cambios] --> BF1(((Fin por excepción)))
        B5[5. Descontar puntos del saldo del cliente de forma atómica]
        D22{¿Actualización de saldo exitosa?}
        E5b[5b. Excepción: Revertir descuento e informar indisponibilidad del servicio] --> BF2(((Fin por excepción)))
        FORK2[=== Barra de Bifurcación Concurrente ===]
        B6a[6a. Generar código único de cupón de recompensa]
        B6b[6b. Registrar movimiento de canje en historial y recalcular nivel Espresso/Plata/Oro]
        JOIN2[=== Barra de Unión Concurrente ===]
    end

    B1 --> B2 --> D20
    D20 -- "[cumpleaños activo y bono anual disponible]" --> B3a --> B3
    D20 -- "[sin bono de cumpleaños pendiente]" --> B3
    B3 --> B4 --> D21
    D21 -- "[saldo de puntos < costo de recompensa]" --> E4b
    D21 -- "[saldo de puntos >= costo de recompensa]" --> B5 --> D22
    D22 -- "[error al actualizar saldo]" --> E5b
    D22 -- "[descuento aplicado con éxito]" --> FORK2
    FORK2 --> B6a --> JOIN2
    FORK2 --> B6b --> JOIN2
    JOIN2 --> B7
```
