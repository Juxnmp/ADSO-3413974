# A6 · Vista de Despliegue del Software · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593103 · Criterio 6 (Peso 10)**

La vista de despliegue modela la topología física/virtual de implantación de **CoffeeCol / Tantico Café** a través de **cuatro (4) nodos de ejecución** (superando el mínimo exigible de 3 nodos), detallando los artefactos de software alojados en cada nodo, los protocolos y puertos exactos de cada canal de comunicación y las decisiones de implantación que atienden requisitos no funcionales (seguridad de red, rendimiento y disponibilidad).

---

## 1. Diagrama de Despliegue UML con Nodos, Artefactos y Protocolos (Mermaid)

```mermaid
flowchart LR
    subgraph N1 ["<<device>> Nodo 1: Cliente (PC / Móvil 360px-1920px)"]
        ART1["<<artifact>>
Navegador Web Moderno
- Vistas HTML5 / Bootstrap 5.3
- Bundle JS ES6+ (service.js, auth.js)
- Chart.js v4 + Mapa SVG Huila
- Carrito en localStorage"]
    end

    subgraph N2 ["<<executionEnvironment>> Nodo 2: Servidor Web y Aplicación (Apache 2.4 + PHP 8.5)"]
        ART2["<<artifact>>
API REST CoffeeCol (/api/*.php)
- CheckoutFacade & ServicioFidelizacion
- Middleware JWT HS256 & Firebase Verifier
- ConexionPdo Singleton + .env"]
    end

    subgraph N3 ["<<databaseServer>> Nodo 3: Servidor de Base de Datos (Red Privada)"]
        ART3[("<<artifact>>
MariaDB 10.4 (Motor InnoDB)
- Esquema coffeecol (10 tablas 3FN)
- Índices B-Tree y Backups automáticos")]
    end

    subgraph N4 ["<<cloudService>> Nodo 4: Nube Externa Google Firebase"]
        ART4["<<artifact>>
Firebase Authentication
- OAuth 2.0 Google Sign-In
- Emisor Magic Link & JWKS Públicos"]
    end

    N1 -- "HTTPS / TLS 1.3 · Puerto TCP 443
(JSON REST + Cookie fb_token / Bearer JWT)" --> N2
    N1 -- "HTTPS · Puerto TCP 443
(SDK Cliente Firebase Auth)" --> N4
    N2 -- "Protocolo MySQL PDO · Puerto TCP 3306
(Solo Red Interna / Loopback 127.0.0.1)" --> N3
    N2 -- "HTTPS · Puerto TCP 443
(Descarga Certificados Públicos JWKS)" --> N4
```

---

## 2. Especificación de Nodos, Artefactos, Protocolos y Decisiones frente a RNF

| # | Nodo de Despliegue | Artefactos que Aloja | Conexiones Salientes / Entrantes (Protocolo y Puerto) | Decisión de Implantación que Responde a un RNF |
|---|---|---|---|---|
| **N1** | **`<<device>>` Nodo Cliente (Dispositivo Móvil o Escritorio)** | • Navegador web compatible (Chrome, Edge, Firefox, Safari).<br>• Interfaz responsiva Bootstrap 5.3, mapa vectorial SVG del Huila, scripts ES6+ (`js/service.js`, `js/auth.js`), motor gráfico `Chart.js v4` y persistencia local del carrito (`localStorage`). | • **Hacia Nodo 2:** `HTTPS (TLS 1.3)` sobre puerto **`TCP 443`** (intercambio JSON REST, cookie `fb_token` y cabecera `Authorization: Bearer <JWT>`).<br>• **Hacia Nodo 4:** `HTTPS` sobre puerto **`TCP 443`** (flujo OAuth 2.0 de Firebase SDK). | • **Atiende `RNF-002` (< 500 ms en carrito) y `RNF-011` (Responsivo 360–1920 px):** Al gestionar las adiciones y cantidades del carrito directamente en `localStorage` en el Nodo Cliente antes del checkout, la respuesta visual es instantánea (< 50 ms) sin latencia de red. |
| **N2** | **`<<executionEnvironment>>` Nodo Servidor de Aplicación (Apache 2.4 + PHP 8.5)** | • Endpoints de la API REST (`api/products.php`, `orders.php`, `recompensas.php`, `reports.php`, `perfil.php`, `direcciones.php`, `favoritos.php`, `announcements.php`).<br>• Middleware de seguridad (`includes/auth.php`, `auth_helper.php`, `auth_middleware.php`).<br>• Librerías Composer (`firebase/php-jwt`, `kreait/firebase-php`, `vlucas/phpdotenv`) y archivo `.env` fuera de la raíz pública. | • **Recibe de Nodo 1:** `HTTPS` puerto **`TCP 443`** (con cabeceras CORS restringidas al dominio autorizado).<br>• **Hacia Nodo 3:** Protocolo nativo MySQL vía `PDO` sobre puerto **`TCP 3306`** en red privada.<br>• **Hacia Nodo 4:** `HTTPS` puerto **`TCP 443`** para verificar certificados públicos de Google. | • **Atiende `RNF-004`, `RNF-006`, `RNF-007` y `RNF-014`:** Aplica cabeceras CORS restringidas (`RNF-007`), recalcula totales de pedidos en el servidor (`RNF-006`) y mantiene caché local de validación de tokens para tolerar microcortes hacia Firebase (`RNF-014`). |
| **N3** | **`<<databaseServer>>` Nodo Base de Datos (MariaDB 10.4 InnoDB)** | • Motor relacional MariaDB 10.4 con almacenamiento transaccional `InnoDB`.<br>• Esquema `coffeecol` normalizado en 3FN (10 tablas, llaves foráneas, restricciones `CHECK` e índices B-Tree).<br>• Demonio de respaldo automático diario (`mysqldump` cifrado). | • **Recibe únicamente de Nodo 2:** Protocolo MySQL sobre puerto **`TCP 3306`** ligado a la interfaz privada (`127.0.0.1` / VLAN interna), bloqueando todo tráfico desde Internet. | • **Atiende `RNF-001` (≤ 3 s), `RNF-015` (Atomicidad ACID) y Seguridad de Red:** El puerto `3306` está cerrado al exterior (solo accesible por el Nodo 2), reduciendo la superficie de ataque, mientras que el motor `InnoDB` con índices B-Tree garantiza transacciones atómicas y consultas del catálogo en < 150 ms. |
| **N4** | **`<<cloudService>>` Nodo Nube Externa (Google Firebase Auth)** | • Servicio administrado de identidad `cafetantico` en Google Cloud.<br>• Emisor de tokens JWT RS256 para Google Sign-In y enlaces mágicos (*Magic Link*). | • **Recibe de Nodo 1 y Nodo 2:** `HTTPS (TLS 1.3)` sobre puerto **`TCP 443`**. | • **Atiende `RNF-021` (Ley 1581 de 2012) y Seguridad de Clientes:** Delega la autenticación de consumidores finales en infraestructura certificada ISO 27001 de Google sin almacenar contraseñas de clientes en la base de datos propia. |
