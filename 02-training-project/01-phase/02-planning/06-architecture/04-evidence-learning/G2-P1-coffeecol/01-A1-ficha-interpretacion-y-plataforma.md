# A1 · Ficha de Interpretación del Análisis y Plataforma Tecnológica · CoffeeCol / Tantico Café

**Competencia 220501095 · RAP 593103 · Criterio 1 (Peso 10)**  
**Insumo de análisis:** Especificación de Requisitos de Software (SRS IEEE 830) e Informe de Análisis ([`G1-P2-coffeecol/07-informe-analisis.md`](../../../../01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md)).

---

## 1. Requisitos Funcionales y No Funcionales Seleccionados para el Diseño

Se seleccionan **18 Requisitos Funcionales (RF)** representativos del núcleo transaccional, de seguridad, fidelización y analítica (superando el mínimo exigible de 8 RF) y **6 Requisitos No Funcionales (RNF)** con sus métricas exactas (superando el mínimo exigible de 3 RNF), todos con su ID original del SRS:

### 1.1 Requisitos Funcionales Seleccionados (18 RF del SRS)

| ID SRS | Módulo | Descripción técnica del requisito funcional | Caso de Uso (G1) |
|---|---|---|---|
| **RF-002** | Presentación | Presentar mapa interactivo SVG del Huila con los 37 municipios y sus datos cafeteros asociados. | `CU-02` |
| **RF-006** | Catálogo | Listar los productos disponibles organizados en 5 categorías (tueste claro, medio, oscuro, cápsulas y origen especial). | `CU-02` |
| **RF-007** | Catálogo | Permitir filtrar el catálogo por categoría de producto y búsqueda dinámica. | `CU-02` |
| **RF-011** | Carrito | Permitir agregar productos al carrito de compras y modificar cantidades o eliminar ítems (`RF-012`). | `CU-04` |
| **RF-014** | Carrito / Checkout | Calcular automáticamente subtotal, costo de envío ($12.000 COP o gratuito para compras > $150.000 COP) y total. | `CU-04`, `CU-13` |
| **RF-017** | Checkout | Capturar y validar (`RF-018`) nombre, apellido, correo, teléfono, ciudad y dirección de envío en el checkout. | `CU-03` |
| **RF-020** | Checkout | Registrar el pedido de forma transaccional y generar número de orden único (`TAN-YYYYMMDD-NNNN`). | `CU-03`, `CU-13` |
| **RF-022** | Pedidos | Gestionar el ciclo de estados del pedido: `pendiente → procesando → enviado → entregado` o `cancelado`. | `CU-11` |
| **RF-023** | Autenticación | Autenticar clientes mediante Google Sign-In y enlace mágico (`RF-024`) a través de Firebase Authentication. | `CU-01` |
| **RF-025** | Autenticación | Autenticar administradores con usuario y contraseña (`bcrypt`), emitiendo token JWT HS256 con expiración de 1 h y límite de 5 intentos / 15 min (`RF-026`). | `CU-09` |
| **RF-027** | Autenticación | Registrar o actualizar (*upsert*) al cliente autenticado por Firebase en la base de datos relacional. | `CU-01` |
| **RF-032** | Perfil | Consultar historial de pedidos del cliente junto con sus ítems y estado actual. | `CU-06` |
| **RF-033** | Perfil | Gestionar libreta de direcciones guardadas del cliente (crear, listar, marcar principal, eliminar). | `CU-07` |
| **RF-036** | Favoritos | Persistir y consultar los productos favoritos (*wishlist*) del cliente autenticado. | `CU-07` |
| **RF-038** | Fidelización | Asignar puntos por compra (1 pto / $1.000 COP) y clasificar en niveles *Espresso* (<500), *Plata* (500–999) u *Oro* (≥1000). | `CU-03`, `CU-06` |
| **RF-039** | Fidelización | Otorgar bono anual de 100 puntos por cumpleaños una única vez por año calendario y registrar movimientos (`RF-040`). | `CU-14`, `CU-06` |
| **RF-041** | Fidelización | Permitir el canje de recompensas (300, 500 y 1000 puntos) descontando saldo y emitiendo cupón único. | `CU-05`, `CU-15` |
| **RF-045** | Administración | Crear, actualizar y eliminar (`RF-046`) productos del catálogo con imagen, y consultar KPIs y reportes con gráficos (`RF-051`, `RF-052`). | `CU-10`, `CU-12` |

### 1.2 Requisitos No Funcionales Seleccionados (6 RNF con métrica verificable)

| ID SRS | Categoría ISO 25010 | Especificación y métrica verificable |
|---|---|---|
| **RNF-001** | Rendimiento | El catálogo de productos debe cargar y responder en un tiempo **≤ 3,0 segundos** bajo condiciones normales de red. |
| **RNF-004** | Seguridad | Todo endpoint administrativo o de datos sensibles debe **verificar criptográficamente la firma del token JWT (HS256) o Firebase ID Token** antes de responder, sin *fallbacks* inseguros. |
| **RNF-005** | Seguridad | Las contraseñas de administradores deben almacenarse con **hash y sal mediante `bcrypt` (`password_hash` / `password_verify` costo ≥ 10)**, nunca en texto plano. |
| **RNF-006** | Seguridad / Integridad | El subtotal, costo de envío y total de cada pedido deben **recalcularse obligatoriamente en el servidor** a partir de los precios vigentes en la base de datos, ignorando totales enviados desde el cliente. |
| **RNF-009** | Seguridad / Mantenibilidad | Todas las credenciales de base de datos y claves secretas (`JWT_SECRET`, `DB_HOST`, `DB_PASS`) deben cargarse desde variables de entorno (`.env`) y nunca quedar fijas en el código. |
| **RNF-015** | Confiabilidad / Atomicidad | Las operaciones críticas de escritura (registro de pedido con sus ítems y acreditación/canje de puntos) deben ejecutarse en **transacciones atómicas ACID (`beginTransaction` / `commit` / `rollBack`)**. |

---

## 2. Actores, Restricciones y Plataforma Tecnológica Justificada

| Elemento | Definición y Justificación Técnica (con ≥ 3 condiciones concretas del caso CoffeeCol) |
|---|---|
| **Actores del sistema** | **1. Visitante:** navega el catálogo y el mapa del Huila, gestiona carrito local y envía formulario de contacto.<br>**2. Cliente Registrado:** actor autenticado vía Firebase que realiza checkout, gestiona direcciones/favoritos y acumula/canjea puntos Tantico.<br>**3. Administrador:** operador autenticado con JWT HS256 que administra catálogo, anuncios, estados de pedidos, clientes y reportes KPI.<br>**4. Servicio Externo Firebase Auth:** proveedor OAuth 2.0 (Google Sign-In y Magic Link). |
| **Restricciones del proyecto** | • Equipo de 3 desarrolladores con despliegue local en pila Apache (XAMPP) y proyección a VPS Linux.<br>• Presupuesto acotado de microempresa regional que exige software libre / código abierto sin costos de licenciamiento por núcleo.<br>• Moneda única en Pesos Colombianos (COP) e interfaz web responsiva en español (`es-CO`) bajo cumplimiento de Ley 1581 de 2012 y Ley 527 de 1999. |
| **Lenguaje Orientado a Objetos seleccionado y justificación** | **PHP 8.5 con Programación Orientada a Objetos (POO), tipado estricto y extensión PDO**, complementado con **JavaScript ES6+** en el cliente.<br>**Justificación con 4 condiciones concretas del caso:**<br>1. *Ecosistema de seguridad ya integrado en el proyecto:* soporte nativo en Composer para `firebase/php-jwt` v7.0, `kreait/firebase-php` v5.26, `lcobucci/jwt` v4.2 y `vlucas/phpdotenv` v5.6.<br>2. *Soporte nativo de transacciones y sentencias preparadas:* la clase `PDO` de PHP 8.5 permite encapsular transacciones atómicas (`RNF-015`) y prevenir inyección SQL en pedidos y puntos.<br>3. *Baja huella de memoria y velocidad de respuesta:* ejecución rápida sobre Apache que permite cumplir la métrica de carga del catálogo ≤ 3 s (`RNF-001`) en hardware económico.<br>4. *Dominio técnico del equipo:* los 3 integrantes del equipo dominan PHP 8.5 y JavaScript ES6+, reduciendo el riesgo técnico y facilitando el mantenimiento (`RNF-016`). |
| **Tipo y motor de Base de Datos seleccionado y justificación** | **Base de Datos Relacional (RDBMS): MySQL / MariaDB 10.4 con motor transaccional InnoDB** (codificación `utf8mb4_unicode_ci`).<br>**Justificación con 4 condiciones concretas del caso:**<br>1. *Exigencia de transacciones ACID (`RNF-015`):* el registro de un pedido (`pedido` + múltiples filas en `pedido_item` + suma en `usuario.puntos` + fila en `puntos_historial`) exige atomicidad; si falla un ítem, `ROLLBACK` deshace todo.<br>2. *Integridad referencial estricta:* las relaciones estructuradas entre usuarios, direcciones, categorías, productos, pedidos, ítems y recompensas requieren llaves foráneas (`ON DELETE RESTRICT / CASCADE`) y restricciones `CHECK` sobre precios y saldos de puntos.<br>3. *Consultas analíticas agregadas complejas (`RF-051`, `RF-052`):* el módulo de reportes requiere `JOIN`, `GROUP BY`, `SUM`, `AVG` y funciones temporales sobre ventas históricas en menos de 5 s (`RNF-003`).<br>4. *Portabilidad y costo cero (`RNF-020`):* licencia GPLv2 gratuita y compatibilidad directa entre entornos locales (XAMPP) y servidores cloud Linux. |

---

## 3. Lista de Entregables de Diseño Definidos para la Guía 2

1. **Producto 1 (`G2-P1-coffeecol/`):**
   - `01-A1-ficha-interpretacion-y-plataforma.md`: Ficha técnica de interpretación y plataforma tecnológica.
   - `02-A2-A3-diagrama-clases-y-patrones.md` + `.drawio` + `.svg`: Diagrama de clases de diseño orientado a objetos (12 clases con separación de responsabilidades) y aplicación de 3 patrones GoF (**Strategy**, **Facade** y **Singleton**).
   - `03-A4-arquitectura-software.md` + `.drawio` + `.svg`: Arquitectura en 3 capas estrictas y tabla de decisiones arquitectónicas frente a 6 RNF con alternativas descartadas.
   - `04-A5-vista-componentes.md` + `.drawio` + `.svg`: Vista de 6 componentes con interfaces provistas y requeridas.
   - `05-A6-vista-despliegue.md` + `.drawio` + `.svg`: Vista de despliegue en 4 nodos con artefactos, puertos, protocolos y decisiones de RNF.
   - `06-A7-matriz-trazabilidad-diseno.md`: Matriz bidireccional Análisis (RF/RNF) ↔ Diseño (Clases, Tablas, Componentes y Patrones).
2. **Producto 2 (`G2-P2-coffeecol/`):**
   - `01-B1-B2-modelo-conceptual-y-logico.md` + `.drawio` + `.svg`: Modelo conceptual ajustado, cuadro de reglas de transformación y modelo lógico relacional de 10 tablas en 3FN.
   - `02-B3-normalizacion-paso-a-paso.md`: Evidencia paso a paso (0FN → 1FN → 2FN → 3FN) de 2 tablas complejas del proyecto (una con llave compuesta y dependencia parcial; otra con dependencias transitivas).
   - `03-B4-diccionario-datos.md`: Diccionario de datos del 100 % de las 10 tablas y sus columnas.
   - `04-B5-script-sql-y-evidencia.sql` y `04-B5-evidencia-ejecucion.md`: Script DDL ejecutado en un motor real sin errores con `ON DELETE` y restricciones `CHECK`.
   - `05-B6-politicas-seguridad-y-roles.md`: 8 políticas de seguridad (Integridad, Confidencialidad, Disponibilidad) y matriz de 4 roles contra las 10 tablas.
   - `06-B7-lista-chequeo-y-hallazgos.md`: Lista de chequeo de 24 criterios medibles con severidad aplicada a P1 y P2, y registro de hallazgos corregidos.
