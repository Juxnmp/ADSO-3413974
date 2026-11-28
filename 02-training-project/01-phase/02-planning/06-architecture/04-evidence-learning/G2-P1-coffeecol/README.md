# README de entrega · Guía 2: Diseño de la solución · Producto 1

## 1. Datos de la entrega

| Campo | Valor |
|---|---|
| Producto | P1 (artefactos de diseño) |
| Usuario de GitHub del autor | `@Juxnmp` |
| Ficha | 3413974 |
| Caso elegido (nombre del proyecto) | **CoffeeCol / Tantico Café** — Plataforma web de comercio electrónico y fidelización para café de especialidad del Huila (`https://github.com/estiben08/cafe`) |
| Enlace al informe de análisis o SRS del caso (ruta en tu fork) | [`02-training-project/01-phase/01-analysis/02-requirements/04-evidence-learning/SRS_CoffeeCol_IEEE830_SENA_ADSO.docx`](../../../../01-analysis/02-requirements/04-evidence-learning/SRS_CoffeeCol_IEEE830_SENA_ADSO.docx) e Informe de Análisis [`02-training-project/01-phase/01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md`](../../../../01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md) |
| Cuenta de GitHub con la que haces los commits | `@Juxnmp` |

## 2. Origen del insumo y trabajo en equipo

| Pregunta | Respuesta |
|---|---|
| ¿El SRS / informe de análisis lo elaboró un equipo? ¿Cuántas personas? | Sí, el SRS IEEE 830 (54 RF y 22 RNF) y el repositorio base (`estiben08/cafe`) fueron elaborados por nuestro equipo de proyecto formativo de 3 aprendices (`@Juxnmp`, `@estiben08` y `@joanvargas130204`); el informe de análisis verificado de la Guía 1 lo estructuré individualmente en `G1-P2-coffeecol`. |
| ¿Qué parte del SRS es tuya? | La estructuración bajo norma IEEE 830-1998, la especificación de los requerimientos no funcionales ISO/IEC 25010 (`RNF-001` a `RNF-022`), la caracterización de los casos de uso y la trazabilidad completa de los 54 RF. |
| ¿Los artefactos de esta entrega los hiciste tú solo? | **Sí.** Todos los artefactos de diseño de esta carpeta (`A1` a `A7`, incluyendo mi diagrama de 12 clases/interfaces con los patrones GoF *Strategy, Facade y Singleton*, la arquitectura en 3 capas, la vista de 7 componentes, la vista de despliegue en 4 nodos y la matriz de trazabilidad) son de **mi autoría individual**. |
| ¿Otro aprendiz usó o te compartió archivos de esta entrega? | Compartimos únicamente el insumo SRS del equipo (`SRS_CoffeeCol_IEEE830_SENA_ADSO.docx`) y el código base de `estiben08/cafe`; el diseño orientado a objetos, la selección de patrones GoF (*Strategy, Facade, Singleton*) y las vistas arquitectónicas de esta carpeta son completamente individuales. |

## 3. Qué reutilicé, qué ajusté y qué hice nuevo

| Artefacto | Archivo en esta carpeta | Origen (ruta en mi fork o «nuevo») | Qué ajusté o agregué |
|---|---|---|---|
| **A1. Ficha de interpretación y plataforma** | [`01-A1-ficha-interpretacion-y-plataforma.md`](./01-A1-ficha-interpretacion-y-plataforma.md) | `03-execute/14-week/02-optional-activity/CoffeeCol_Normativa.docx` e Informe de Análisis `G1-P2-coffeecol/07-informe-analisis.md` | Seleccioné 18 RF y 6 RNF con sus IDs y métricas del SRS, y justifiqué técnicamente PHP 8.5 POO (PDO) y MariaDB 10.4 InnoDB con 4 condiciones concretas del caso. |
| **A2. Diagrama de clases de diseño** | [`02-A2-A3-diagrama-clases-y-patrones.md`](./02-A2-A3-diagrama-clases-y-patrones.md), [`.drawio`](./02-A2-A3-diagrama-clases-y-patrones.drawio) y [`.svg`](./02-A2-A3-diagrama-clases-y-patrones.svg) | `03-execute/15-week/02-optional-activity/Diagram De Clases.pdf` y `Diagrama_UML.svg` | Refactoricé el diagrama preliminar (que mezclaba responsabilidades) en **12 clases/interfaces de diseño** con atributos tipados, visibilidad, métodos con parámetros, multiplicidades, herencia (`Usuario`), composición (`Pedido *-- DetallePedido`), agregación (`CategoriaProducto o-- Producto`) y polimorfismo (`IEstrategiaEnvio`). |
| **A3. Patrones de diseño GoF** | [`02-A2-A3-diagrama-clases-y-patrones.md`](./02-A2-A3-diagrama-clases-y-patrones.md) (Sección 3) | **Nuevo** (basado en la refactorización de `api/orders.php` e `includes/auth_helper.php` de `estiben08/cafe`) | Apliqué y justifiqué **3 patrones GoF**: **Strategy** (`IEstrategiaEnvio` con `EnvioEstandar` y `EnvioGratuitoMayor150k`), **Facade** (`CheckoutFacade` para orquestar el checkout atómico) y **Singleton** (`ConexionPdo`). |
| **A4. Arquitectura del software** | [`03-A4-arquitectura-software.md`](./03-A4-arquitectura-software.md), [`.drawio`](./03-A4-arquitectura-software.drawio) y [`.svg`](./03-A4-arquitectura-software.svg) | **Nuevo** | Definí la arquitectura en **3 Capas Estrictas sin saltos de capa** con comunicación HTTP/REST JSON y PDO TCP 3306, más la tabla de decisiones frente a 6 RNF con alternativas descartadas. |
| **A5. Vista de componentes** | [`04-A5-vista-componentes.md`](./04-A5-vista-componentes.md), [`.drawio`](./04-A5-vista-componentes.drawio) y [`.svg`](./04-A5-vista-componentes.svg) | **Nuevo** | Modelé **7 componentes** (`C1` a `C7`) con sus interfaces provistas y requeridas (`IAutorizacion`, `ICatalogo`, `IPedidos`, `IFidelizacion`, `IReportes`, `IDatosPDO`), clases agrupadas y requisitos atendidos. |
| **A6. Vista de despliegue** | [`05-A6-vista-despliegue.md`](./05-A6-vista-despliegue.md), [`.drawio`](./05-A6-vista-despliegue.drawio) y [`.svg`](./05-A6-vista-despliegue.svg) | **Nuevo** | Modelé **4 nodos de despliegue** (`Cliente Navegador`, `Servidor Apache + PHP 8.5`, `Servidor MariaDB 10.4` y `Google Firebase Auth Cloud`) con sus artefactos, protocolos (`HTTPS 443`, `TCP 3306`) y decisiones frente a RNF. |
| **A7. Matriz de trazabilidad análisis → diseño** | [`06-A7-matriz-trazabilidad-diseno.md`](./06-A7-matriz-trazabilidad-diseno.md) | **Nuevo** (evolución de la matriz de análisis `G1-P2`) | Mapeé en doble vía el **100 % de los 54 RF** hacia las 12 clases de diseño, las 10 tablas del modelo lógico 3FN, los 7 componentes y las decisiones/patrones. |

**Qué reutilicé (resumen en 3 a 5 líneas):**
Reutilicé el alcance y roles de `CoffeeCol_Normativa.docx` (`03-execute/14-week`), el diagrama de clases preliminar de la semana 15 (`03-execute/15-week/02-optional-activity/Diagram De Clases.pdf`), el informe de análisis de `G1-P2-coffeecol` y la lógica real implementada en el repositorio del proyecto `estiben08/cafe` (`api/orders.php`, `api/recompensas.php`, `api/products.php`, `api/reports.php` e `includes/auth_helper.php`).

**Qué ajusté para llevarlo al estándar de la rúbrica (resumen en 3 a 5 líneas):**
En el código y diagrama inicial se mezclaban controladores HTTP, consultas SQL (`mysqli` y `PDO`) y reglas de negocio en un mismo archivo. Ajusté el diseño aplicando separación estricta de responsabilidades en 12 clases con visibilidad y tipos, agregué composición entre `Pedido` y `DetallePedido`, agregación entre `CategoriaProducto` y `Producto`, herencia desde `Usuario` y polimorfismo mediante la interfaz `IEstrategiaEnvio`.

**Qué hice completamente nuevo (resumen en 3 a 5 líneas):**
Construí desde cero la aplicación de los 3 patrones GoF (**Strategy** para liquidación de envío, **Facade** en `CheckoutFacade` y **Singleton** en `ConexionPdo`), el diagrama de arquitectura en 3 capas con tabla de decisiones para 6 RNF y alternativas descartadas, la vista de 7 componentes con interfaces provistas/requeridas, la vista de despliegue en 4 nodos con puertos/protocolos y la matriz de trazabilidad bidireccional A7.

## 4. Autoverificación de mínimos

**Si es P1:**
- [x] A1 Ficha de interpretación: ≥ 8 RF y ≥ 3 RNF con ID; plataforma justificada (18 RF y 6 RNF documentados)
- [x] A2 Diagrama de clases: ≥ 8 clases, tipos, métodos, multiplicidades, ≥ 1 composición/agregación y ≥ 1 herencia o interfaz (con ≥ 2 implementaciones) (12 clases/interfaces)
- [x] A3 ≥ 2 patrones GoF distintos aplicados en el diagrama (al menos uno distinto de singleton) (3 patrones: Strategy, Facade y Singleton)
- [x] A4 Arquitectura con diagrama y tabla de ≥ 3 RNF → decisión (6 RNF con alternativa descartada)
- [x] A5 Vista de componentes: ≥ 5 componentes con interfaces (7 componentes)
- [x] A6 Vista de despliegue: ≥ 3 nodos con artefactos y protocolos (4 nodos)
- [x] A7 Matriz de trazabilidad análisis → diseño (100 % de los 54 RF y 12 clases trazadas)
- [x] Fuente editable e imagen exportada de cada diagrama (`.drawio` + `.md` Mermaid + `.svg` + `.png`)

## 5. Historial de commits

| Día | Qué avancé (mensaje del commit) |
|---|---|
| `2026-11-26 / 2026-11-27` (Día 1 · Commit [`4bc6f02`](https://github.com/Juxnmp/ADSO-3413974/commit/4bc6f02)) | `feat(G2-P1): ficha A1, diagrama clases A2, patrones GoF A3, arquitectura A4, componentes A5, despliegue A6 y matriz A7 CoffeeCol` |
| `2026-11-28` (Día 2) | Exportación de imágenes `.png` de las 4 vistas UML, verificación automática de consistencia A1↔A7 (`40/40 OK`) y enlace al SRS del equipo en `02-requirements` |

## 6. Uso de inteligencia artificial (declaración obligatoria)

| Herramienta | Para qué la usé | Qué verifiqué o cambié después |
|---|---|---|
| Asistente de IA en Antigravity IDE (Claude / Gemini) | Apoyo en la generación de los archivos vectoriales `.svg` y `.drawio` para el diagrama de clases, arquitectura, componentes y despliegue, y estructuración de tablas Markdown según `Plantillas_G2.md`. | Verifiqué que ninguna clase mezclara responsabilidades de áreas distintas (regla 5 de la rúbrica), que los patrones *Strategy*, *Facade* y *Singleton* correspondieran exactamente a la lógica real de `orders.php` y `auth_helper.php` de CoffeeCol, y que todas las asociaciones tuvieran multiplicidades en ambos extremos. |

## 7. Enlaces

- Informe de análisis / SRS del caso: [`../../../../01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md`](../../../../01-analysis/03-conceptual-model/04-evidence-learning/G1-P2-coffeecol/07-informe-analisis.md)
- Carpeta de esta entrega en GitHub: `https://github.com/Juxnmp/ADSO-3413974/tree/main/02-training-project/01-phase/02-planning/06-architecture/04-evidence-learning/G2-P1-coffeecol`
- Repositorio del código fuente del proyecto: `https://github.com/estiben08/cafe`

## 8. Declaración de autoría

Declaro que los artefactos de esta carpeta son de mi autoría, que lo que reutilicé de mi trabajo del año o de otras fuentes está indicado en la sección 3, que no entregué como propio material del instructor ni de otros aprendices, y que puedo explicar cada artefacto en la verificación oral.

Usuario de GitHub: `@Juxnmp`  Fecha: `2026-11-26`
