# A1 y A2 · Formato Propio de Ficha Técnica (14 Campos) y 4 Fichas Técnicas Diligenciadas · CoffeeCol / Tantico Café

**Competencia 220501094 · RAP 593060 · Criterios C1 (Peso 15) y C2 (Peso 20)**  
**Variante del escenario aplicada (Anexo A de `Rubricas_G3.md`):** **Variante B** (adoptada explícitamente como supuesto individual dado que el instructor no asignó variante por aprendiz y el compañero de equipo `@joanvargas130204` trabajó la Variante A): 120 usuarios registrados activos / operadores por sede, **30 usuarios concurrentes en hora pico**, **2 sedes operativas** en Neiva y Pitalito — Huila, **disponibilidad mensual objetivo de 99,5 %** y **tope de presupuesto de primer año de $70.000.000 COP**, TRM de referencia $4.000 COP/USD. *(Nota: Las hojas de cálculo `.xlsx` incluyen selector paramétrico para las variantes A, B, C y D).*

---

## 1. Artefacto A1 · Formato Propio de Ficha Técnica Estándar (14 Campos)

Este formato propio se diseñó tomando como referente estructural los estándares **ISO/IEC/IEEE 29148:2018** (especificación de atributos verificables) e **ISO/IEC 25010:2011** (características medibles de calidad de producto software e infraestructura), evitando exigir marcas comerciales o modelos propietarios salvo compatibilidad técnica justificada. Se compone de **14 campos obligatorios** (superando el mínimo de 12 campos) y se aplica de manera uniforme en las 4 fichas técnicas de la sección 2:

| N.º Campo | Nombre del Campo en el Formato | Descripción y Regla de Diligenciamiento |
|---|---|---|
| **1** | **Código de Ficha y Versión** | Identificador único (`FT-SW-01`, `FT-HW-01`, etc.), versión y fecha de emisión. |
| **2** | **Nombre del Componente / Activo** | Denominación genérica técnica del software, servicio cloud o infraestructura (sin exigir marca comercial). |
| **3** | **Categoría y Nodo de Arquitectura** | Clasificación (`Software Propio`, `Software Base / Servicio`, `Infraestructura / Nube`, `Equipo de Cómputo`) y nodo de la vista de despliegue A6 donde se aloja. |
| **4** | **Descripción Funcional y Propósito** | Función técnica que cumple dentro de la solución **CoffeeCol / Tantico Café**. |
| **5** | **Cantidad y Unidad de Medida** | Cantidad requerida derivada de la **Variante B** (2 sedes, 120 usuarios totales, 30 concurrentes) y su unidad (`instancia`, `licencia`, `servidor virtual`, `unidad`). |
| **6** | **Tabla de Características Técnicas Medibles (≥ 6)** | Mínimo 6 atributos técnicos cuantificables, cada uno con: **(6a) Característica**, **(6b) Valor exigido**, **(6c) Unidad de medida** y **(6d) Método de verificación objetiva**. |
| **7** | **Normas y Estándares Aplicables** | Estándares técnicos y legales que cumple el componente (ISO/IEC 25010, TLS 1.3, Ley 1581 de 2012, IEEE 830, etc.). |
| **8** | **Requisitos de Compatibilidad e Interoperabilidad** | Sistemas operativos, navegadores, protocolos (`HTTPS 443`, `TCP 3306`) o APIs con los que debe interoperar. |
| **9** | **Tipo de Licenciamiento y Titularidad** | Naturaleza de la licencia (Propietaria a medida, MIT, GPLv2, Apache 2.0, Suscripción IaaS/PaaS). |
| **10** | **Condiciones de Garantía y Soporte Técnico** | Plazo de garantía mínima, cobertura de actualizaciones y tiempos de respuesta (SLA/ANS). |
| **11** | **Condiciones de Seguridad y Protección de Datos** | Controles de cifrado, autenticación, hash y respaldo exigidos al componente. |
| **12** | **Entregables de Aceptación** | Artefactos o pruebas necesarios para recibir el componente a satisfacción. |
| **13** | **Observaciones y Restricciones** | Supuestos operativos derivados de la Variante B y exclusiones. |
| **14** | **Responsable de Verificación** | Rol técnico encargado de auditar el cumplimiento de la ficha. |

---

## 2. Artefacto A2 · Cuatro (4) Fichas Técnicas Diligenciadas con el Formato Propio

### 2.1 Ficha Técnica 1 (Software Propio) · `FT-SW-01`: Plataforma Web E-Commerce y Fidelización CoffeeCol / Tantico Café

| Campo | Contenido Diligenciado |
|---|---|
| **1. Código y Versión** | `FT-SW-01` · Versión 1.1 · Fecha: `2026-12-04` *(actualizada tras validación B5 Ajuste A-1)* |
| **2. Nombre del Componente** |Aplicación Web de Comercio Electrónico, Trazabilidad de Origen y Fidelización por Puntos **CoffeeCol / Tantico Café** |
| **3. Categoría y Nodo** | **Software / Aplicación Propia a Medida** · Alojada en `Nodo 2 (Servidor de Aplicación)` y ejecutada en `Nodo 1 (Navegador Cliente)` |
| **4. Descripción y Propósito** | Sistema web en 3 capas que gestiona el catálogo de 25 cafés especiales en 5 categorías, mapa vectorial SVG de 37 municipios del Huila, carrito persistente, checkout transaccional con recálculo en servidor, club de puntos (niveles Espresso/Plata/Oro) y panel administrativo con 4 gráficos analíticos y exportación CSV/PDF. |
| **5. Cantidad y Unidad** | **1 instancia productiva** multi-sede (habilitada para **2 sedes operativas**, **120 usuarios activos** y picos de **30 usuarios concurrentes** según Variante B). |
| **7. Normas y Estándares** | ISO/IEC 25010:2011 (calidad de software), ISO/IEC/IEEE 29148:2018, W3C HTML5/CSS3, RFC 7519 (JWT HS256), Ley 1581 de 2012 (Habeas Data) y Ley 527 de 1999 (Comercio Electrónico). |
| **8. Compatibilidad** | Navegadores con motor Chromium, Gecko y WebKit (últimas 2 versiones estables) en resoluciones de 360 px a 1920 px; backend compatible con intérprete PHP ≥ 8.2/8.5, extensión PDO MySQL y protocolo OAuth 2.0. |
| **9. Licenciamiento** | **Licencia de desarrollo a medida con cesión patrimonial al cliente (*Tantico Café*)** o licencia MIT declarada sobre el repositorio del proyecto, cumpliendo la Ley 23 de 1982 y Decisión Andina 351 de 1993. |
| **10. Garantía y Soporte** | **6 meses de garantía correctiva** sin costo adicional tras el paso a producción + **10 horas mensuales de soporte técnico y mantenimiento preventivo** para las 2 sedes *(ajustado de 8 a 10 h/mes tras validación B5 `A-1`)*; atención de incidentes críticos en ≤ 4 horas y disponibilidad mensual comprometida de **99,5 %** (Variante B). |
| **11. Seguridad y Datos** | Contraseñas administrativas con hash y sal (`bcrypt` costo 10), tokens JWT HS256 con expiración de 3600 s, bloqueo de IP tras 5 intentos fallidos en 900 s y recálculo obligatorio de precios en servidor. |
| **12. Entregables** | Código fuente completo en repositorio Git, script DDL `04-B5-script-sql-coffeecol.sql` en 3FN, manual técnico/usuario y acta de pruebas funcionales sobre los 54 RF. |
| **13. Observaciones** | El alcance actual registra pedidos y puntos de fidelización sin cobro financiero en pasarela bancaria externa (fuera del alcance de la v1.0 según SRS sección 1.2). |
| **14. Responsable** | Arquitecto de Software / Líder Técnico (`@Juxnmp`) y Product Owner de Tantico Café. |

**6. Tabla de Características Técnicas Medibles de `FT-SW-01` (7 características verificables):**

| # | 6a. Característica Técnica | 6b. Valor Exigido | 6c. Unidad de Medida | 6d. Método de Verificación Objetiva |
|---|---|---|---|---|
| 1 | Tiempo de respuesta de carga del catálogo (25 productos) | **≤ 3,0** | Segundos (`s`) | Prueba de carga con DevTools Network / ApacheBench simulando 30 usuarios concurrentes (`RNF-001`). |
| 2 | Tiempo de respuesta de operaciones del carrito local | **≤ 500** | Milisegundos (`ms`) | Medición con `performance.now()` en navegador al agregar/modificar ítems en `localStorage` (`RNF-002`). |
| 3 | Tiempo de generación de reportes analíticos (1 año de datos) | **≤ 5,0** | Segundos (`s`) | Cronometraje de petición `GET /api/reports.php` y renderizado de los 4 lienzos de gráficos (`RNF-003`). |
| 4 | Capacidad de concurrencia soportada sin errores HTTP 5xx | **≥ 30** | Usuarios concurrentes | Prueba de estrés con 30 hilos simultáneos durante 5 minutos verificando tasa de error = `0 %` (Variante B). |
| 5 | Adaptabilidad de interfaz gráfica (*Responsive Design*) | **360 a 1920** | Píxeles (`px`) de ancho | Inspección visual y prueba de flujo completo de checkout en viewport móvil (`360×800 px`) y escritorio (`1920×1080 px`). |
| 6 | Costo algorítmico del hash de contraseñas administrativas | **≥ 10** | Factor de costo `bcrypt` (`2^10` rondas) | Verificación del prefijo `$2y$10$` en la columna `administrador.password_hash` y prueba con `password_verify()` (`RNF-005`). |
| 7 | Tiempo de vida máximo (*TTL*) del token administrativo JWT | **60** | Minutos (`min`) | Decodificación del claim `exp - iat = 3600` segundos en el token emitido por `includes/auth.php` (`RNF-010`). |

---

### 2.2 Ficha Técnica 2 (Software Base y Servicios de Plataforma) · `FT-SW-02`: Pila de Ejecución Servidor Web, Intérprete Orientado a Objetos y Motor Relacional

| Campo | Contenido Diligenciado |
|---|---|
| **1. Código y Versión** | `FT-SW-02` · Versión 1.1 · Fecha: `2026-12-03` |
| **2. Nombre del Componente** | Pila de Software Base de Servidor: **Servidor HTTP + Intérprete Backend Orientado a Objetos + Motor de Base de Datos Relacional Transaccional LTS** |
| **3. Categoría y Nodo** | **Software de Base / Plataforma de Ejecución** · Alojado en `Nodo 2 (Aplicación)` y `Nodo 3 (Base de Datos)` |
| **4. Descripción y Propósito** | Entorno de tiempo de ejecución encargado de procesar peticiones HTTPS REST, ejecutar la lógica POO del backend, gestionar variables de entorno y almacenar transaccionalmente las 10 tablas normalizadas en 3FN del esquema `coffeecol`. En desarrollo local (XAMPP) se probó sobre MariaDB 10.4 / MySQL 8.0, pero para producción a 36 meses se especifica actualización obligatoria a **rama LTS con soporte activo hasta 2029 (MariaDB 11.4 LTS)**, dado que la rama 10.4 alcanzó su fin de vida (EOL) en junio de 2024. |
| **5. Cantidad y Unidad** | **1 entorno de producción** + **1 entorno local de desarrollo/pruebas** para las 2 sedes del proyecto (Variante B). |
| **7. Normas y Estándares** | SQL ANSI/ISO 9075, ACID Transactions, HTTP/1.1 y HTTP/2 (RFC 9110), TLS 1.3 (RFC 8446), PSR-4 Autoloading (PHP-FIG) y UTF-8 (`utf8mb4`). |
| **8. Compatibilidad** | Compatible con sistemas operativos Linux de 64 bits (x86_64 / ARM64) y Windows de 64 bits; soporte para extensiones `pdo_mysql`, `openssl`, `mbstring`, `json` y `curl`. |
| **9. Licenciamiento** | **Software Libre / Código Abierto (*Open Source*):** Servidor HTTP bajo Apache License 2.0, intérprete backend bajo PHP License v3.01 y motor relacional bajo GNU GPLv2 ($0 COP en licencias por núcleo). |
| **10. Garantía y Soporte** | Versiones con soporte activo de seguridad (*Active / LTS Support*) durante al menos 36 meses y parches automáticos del repositorio oficial de la distribución Linux. |
| **11. Seguridad y Datos** | Puerto de base de datos (`TCP 3306`) restringido exclusivamente a `127.0.0.1` / red privada interna, cabeceras de seguridad HTTP (`X-Content-Type-Options`, `CORS` restringido) y certificados SSL/TLS renovados automáticamente. |
| **12. Entregables** | Archivos de configuración endurecidos (`php.ini`, `my.cnf`, virtualhost HTTPS), archivo `composer.json` / `composer.lock` y script de inicialización de base de datos. |
| **13. Observaciones** | No se requiere adquirir licencias propietarias de motor de base de datos comercial dado que el volumen de 120 usuarios y 30 concurrentes es cubierto al 100 % por el motor transaccional abierto. |
| **14. Responsable** | Administrador de Infraestructura / Líder Técnico (`@Juxnmp`). |

**6. Tabla de Características Técnicas Medibles de `FT-SW-02` (6 características verificables):**

| # | 6a. Característica Técnica | 6b. Valor Exigido | 6c. Unidad de Medida | 6d. Método de Verificación Objetiva |
|---|---|---|---|---|
| 1 | Versión del intérprete backend con soporte nativo POO y tipado | **≥ 8.2 (8.5 recomendado)** | Versión mayor.menor | Ejecución del comando `php -v` en consola verificando salida `PHP 8.2+` o `8.5.x`. |
| 2 | Límite de memoria asignada por proceso de petición backend | **≥ 256** | Megabytes (`MB`) | Consulta del parámetro `memory_limit` mediante `php -i` o script de diagnóstico. |
| 3 | Capacidad máxima de conexiones simultáneas en el motor relacional | **≥ 150** | Conexiones TCP (`max_connections`) | Ejecución de `SHOW VARIABLES LIKE 'max_connections';` en el motor SQL (cubre 5× el pico de 30 concurrentes de la Variante B). |
| 4 | Tamaño del *buffer pool* en memoria RAM para tablas transaccionales | **≥ 1024** | Megabytes (`MB`) | Consulta de `SHOW VARIABLES LIKE 'innodb_buffer_pool_size';` en el motor de base de datos. |
| 5 | Protocolo criptográfico mínimo permitido en el servidor HTTP | **TLS 1.2 / TLS 1.3** | Versión de protocolo TLS | Escaneo de configuración SSL/TLS (`openssl s_client -connect host:443`) comprobando rechazo de TLS 1.0/1.1. |
| 6 | Tamaño máximo permitido para carga de imágenes de catálogo | **≤ 5** | Megabytes (`MB`) | Verificación de `upload_max_filesize` en servidor y validación en el controlador de productos (`RF-045`). |

---

### 2.3 Ficha Técnica 3 (Infraestructura Cloud / VPS) · `FT-HW-01`: Servidor Virtual Privado (VPS Cloud) para Alojamiento de Producción

| Campo | Contenido Diligenciado |
|---|---|
| **1. Código y Versión** | `FT-HW-01` · Versión 1.0 · Fecha: `2026-11-26` |
| **2. Nombre del Componente** | **Servidor Virtual Privado en la Nube (VPS Cloud IaaS)** para Alojamiento de Aplicación Web y Base de Datos |
| **3. Categoría y Nodo** | **Infraestructura / Hardware Virtualizado en Nube** · Soporta en producción los `Nodos 2 y 3` de la vista de despliegue A6 |
| **4. Descripción y Propósito** | Instancia de cómputo virtual dedicada con almacenamiento de estado sólido NVMe y conectividad redundante para alojar en producción el portal web, la API REST y la base de datos de **CoffeeCol / Tantico Café** atendiendo a las 2 sedes (Neiva y Pitalito) y a los clientes en línea. |
| **5. Cantidad y Unidad** | **1 instancia VPS activa** + **1 espacio de almacenamiento de snapshots/backups** (servicio mensual durante 12 / 36 meses). |
| **7. Normas y Estándares** | ISO/IEC 27001:2022 (seguridad en centro de datos del proveedor cloud), SOC 2 Tipo II, TIA-942 Tier III o superior en centro de datos. |
| **8. Compatibilidad** | Virtualización KVM/HVM compatible con imágenes Ubuntu Server 24.04 LTS / Debian 12 de 64 bits, pila IPv4 + IPv6 y acceso administrativo por SSH con llave pública Ed25519/RSA-4096. |
| **9. Licenciamiento** | **Suscripción de Infraestructura como Servicio (IaaS)** de pago mensual o anual sin cláusula de permanencia forzosa. |
| **10. Garantía y Soporte** | Acuerdo de Nivel de Servicio (**SLA**) del proveedor de infraestructura **≥ 99,5 % de disponibilidad mensual** (alineado con la Variante B), con reemplazo automático de nodo físico ante falla de hardware. |
| **11. Seguridad y Datos** | Firewall perimetral de red que solo expone los puertos `TCP 80/443` (HTTP/HTTPS) y `TCP 22` (SSH con llave), bloqueando `TCP 3306` al exterior; snapshots automáticos semanales y backups diarios cifrados. |
| **12. Entregables** | Dirección IPv4 pública estática, credenciales de consola cloud, certificado SSL/TLS instalado sobre el dominio de CoffeeCol y prueba de latencia desde Colombia. |
| **13. Observaciones** | Dimensionado con holgura del 100 % sobre la demanda calculada en el artefacto A5 para 120 usuarios totales y 30 concurrentes (Variante B). |
| **14. Responsable** | Administrador de Infraestructura / Líder Técnico (`@Juxnmp`). |

**6. Tabla de Características Técnicas Medibles de `FT-HW-01` (7 características verificables):**

| # | 6a. Característica Técnica | 6b. Valor Exigido | 6c. Unidad de Medida | 6d. Método de Verificación Objetiva |
|---|---|---|---|---|
| 1 | Procesamiento virtual dedicado o compartido de alto rendimiento | **≥ 2** | Núcleos virtuales (`vCPU`) a ≥ 2,4 GHz | Ejecución de `lscpu` o `nproc` en la terminal SSH del servidor aprovisionado. |
| 2 | Memoria RAM física asignada a la instancia | **≥ 4** | Gigabytes (`GB` DDR4/DDR5) | Ejecución de `free -m` verificando total ≥ `3900 MB` disponibles. |
| 3 | Almacenamiento primario en unidad de estado sólido | **≥ 80** | Gigabytes (`GB` SSD NVMe) | Ejecución de `df -h /` y prueba de velocidad de lectura secuencial ≥ `500 MB/s` con `fio` o `dd`. |
| 4 | Transferencia mensual de datos / ancho de banda incluido | **≥ 2** | Terabytes por mes (`TB/mes`) a ≥ 1 Gbps | Verificación en el panel de telemetría del proveedor cloud y prueba con `speedtest-cli`. |
| 5 | Disponibilidad mensual garantizada de la infraestructura (SLA) | **≥ 99,5** | Porcentaje mensual (`%`) | Monitoreo externo continuo (cada 60 s con UptimeRobot) verificando caída acumulada ≤ `3,6 horas/mes` (Variante B). |
| 6 | Latencia de red promedio (*Round-Trip Time*) hacia Colombia | **≤ 120** | Milisegundos (`ms`) | Prueba de `ping -c 20` desde red en Neiva, Huila hacia la IP pública del VPS. |
| 7 | Retención de copias de seguridad automatizadas (*Backups*) | **≥ 14** | Días calendario de retención | Inspección del repositorio de backups verificando 14 puntos de restauración diarios consecutivos (RPO ≤ 24 h). |

---

### 2.4 Ficha Técnica 4 (Hardware / Equipos de Operación para las 2 Sedes) · `FT-HW-02`: Estación de Trabajo Portátil para Administración y Despacho en Sede

| Campo | Contenido Diligenciado |
|---|---|
| **1. Código y Versión** | `FT-HW-02` · Versión 1.0 · Fecha: `2026-11-26` |
| **2. Nombre del Componente** | **Computador Portátil Empresarial para Gestión Administrativa, Control de Pedidos y Despacho en Sede** |
| **3. Categoría y Nodo** | **Hardware / Equipo de Cómputo Cliente** · Corresponde al `Nodo 1 (Dispositivo Cliente / Operador)` en cada una de las 2 sedes |
| **4. Descripción y Propósito** | Equipo de cómputo destinado a los operadores administrativos de las **2 sedes de Tantico Café (Sede 1: Neiva y Sede 2: Pitalito)** para administrar el catálogo, monitorear pedidos en tiempo real, actualizar estados de despacho (`RF-048`, `RF-049`) y generar reportes gerenciales en CSV/PDF (`RF-051` a `RF-054`). |
| **5. Cantidad y Unidad** | **2 unidades** (1 equipo por cada una de las **2 sedes** definidas en la **Variante B**). |
| **7. Normas y Estándares** | Certificación de eficiencia energética ENERGY STAR 8.0 / EPEAT Silver, norma IEEE 802.11ax (Wi-Fi 6) y cumplimiento eléctrico RETIE en Colombia. |
| **8. Compatibilidad** | Compatible con sistemas operativos de 64 bits (Windows 11 Pro o distribución Linux Ubuntu Desktop 24.04 LTS) y navegadores modernos con aceleración por hardware para renderizado de lienzos HTML5 Canvas (`Chart.js v4`) y gráficos SVG. |
| **9. Licenciamiento** | Incluye licencia OEM del sistema operativo preinstalado de fábrica o distribución Linux empresarial gratuita. |
| **10. Garantía y Soporte** | **Garantía de fábrica mínima de 12 meses** en Colombia por defectos de fabricación, con soporte de repuestos y centro de servicio autorizado a nivel nacional. |
| **11. Seguridad y Datos** | Chip de seguridad física **TPM 2.0** habilitado para cifrado de disco completo (BitLocker o LUKS AES-256), protegiendo los archivos CSV/PDF exportados con datos de clientes (`Ley 1581 de 2012`). |
| **12. Entregables** | 2 equipos portátiles nuevos en caja sellada, adaptadores de corriente originales, factura legal con seriales registrados y acta de alistamiento con navegador y acceso HTTPS al panel administrativo de CoffeeCol. |
| **13. Observaciones** | Especificación abierta multimarca: cualquier fabricante del mercado que cumpla o supere los 6 parámetros medibles siguientes es elegible en el análisis comparativo de proveedores (Producto 2 · B1). |
| **14. Responsable** | Líder Técnico (`@Juxnmp`) y Administrador de Sede de Tantico Café. |

**6. Tabla de Características Técnicas Medibles de `FT-HW-02` (6 características verificables):**

| # | 6a. Característica Técnica | 6b. Valor Exigido | 6c. Unidad de Medida | 6d. Método de Verificación Objetiva |
|---|---|---|---|---|
| 1 | Procesador principal de arquitectura x86_64 multinúcleo | **≥ 6 núcleos / 8 hilos a ≥ 3,5 GHz (Turbo)** | Núcleos físicos y frecuencia (`GHz`) | Verificación en BIOS/UEFI y utilidad de información del sistema al recibir los 2 equipos. |
| 2 | Capacidad de memoria RAM instalada | **≥ 16** | Gigabytes (`GB` DDR4-3200 o DDR5) | Inspección en administrador de recursos del sistema operativo comprobando `16384 MB` reconocidos. |
| 3 | Unidad de almacenamiento interno de estado sólido | **≥ 512** | Gigabytes (`GB` SSD M.2 NVMe PCIe) | Verificación en administrador de discos y prueba de lectura secuencial ≥ `1500 MB/s` con CrystalDiskMark / `fio`. |
| 4 | Pantalla integrada de alta definición antirreflejo | **≥ 14,0 (Resolución 1920 × 1080 FHD)** | Pulgadas (`"`) y píxeles (`px`) | Verificación de resolución nativa `1920×1080 px` en configuración de pantalla (`RNF-011`). |
| 5 | Conectividad inalámbrica y de red local | **Wi-Fi 6 (802.11ax) + Bluetooth ≥ 5.1** | Estándar IEEE 802.11 | Prueba de conexión a red inalámbrica de la sede y verificación del adaptador de red en el sistema. |
| 6 | Autonomía de batería en trabajo ofimático y navegación web | **≥ 6,0** | Horas (`h`) continuas (Batería ≥ 41 Wh) | Reporte de capacidad de diseño de batería (`powercfg /batteryreport` o `upower -i`). |
