# B3 · Propuesta técnica CoffeeCol / Tantico Café · v1.0 (Variante B)

**Vigencia de la oferta:** 30 días calendario desde su emisión. **Versión:** 1.0.

1. **Resumen ejecutivo.** Plataforma web de comercio electrónico y fidelización para café especial del Huila, para 120 usuarios, 30 concurrentes y 2 sedes (Neiva y Pitalito), disponibilidad 99,5 %. Precio de venta: ver B2 (43.467.725 COP con IVA, bajo el tope de 70.000.000).
2. **Entendimiento de la necesidad.** Venta directa sin intermediarios, trazabilidad de origen, control de pedidos y fidelización (SRS: 54 RF y 22 RNF).
3. **Alcance.** Incluye: catálogo, carrito, checkout atómico, autenticación Firebase/JWT, perfil, puntos, panel admin y reportes. Excluye: pasarela de pagos real, facturación electrónica, apps móviles nativas. Supuestos: internet en las sedes; menos de 50.000 MAU en Firebase.
4. **Solución y arquitectura.** Tres capas, 7 componentes y 4 nodos con HTTPS 443 y MySQL 3306 privado: ver `G2-P1-coffeecol/03-A4` y `05-A6` (diagrama de despliegue propio).
5. **Especificaciones técnicas.** Remite a `G3-P1-coffeecol` (fichas FT-SW-01, FT-SW-02, FT-HW-01, FT-HW-02).
6. **Metodología y cronograma.** Scrum + Kanban. EDT de 10 tareas (días hábiles); duración total: **47 días**; ruta crítica: **T1 → T2 → T3 → T5 → T7 → T8 → T9 → T10**.

| ID | Tarea | Duración | Predecesoras | Inicio temprano | Fin temprano | Holgura | Crítica |
|---|---|---|---|---|---|---|---|
| T1 | Analisis y SRS | 5 | - | 0 | 5 | 0 | SI |
| T2 | Diseno arquitectura y datos | 6 | T1 | 5 | 11 | 0 | SI |
| T3 | Base de datos 3FN | 4 | T2 | 11 | 15 | 0 | SI |
| T4 | Frontend catalogo/carrito | 8 | T2 | 11 | 19 | 20 |  |
| T5 | Backend checkout transaccional | 10 | T3 | 15 | 25 | 0 | SI |
| T6 | Autenticacion Firebase/JWT | 5 | T5 | 25 | 30 | 1 |  |
| T7 | Perfil y puntos | 6 | T5 | 25 | 31 | 0 | SI |
| T8 | Panel admin y reportes | 8 | T6, T7 | 31 | 39 | 0 | SI |
| T9 | Integracion y QA | 5 | T4, T8 | 39 | 44 | 0 | SI |
| T10 | Despliegue y capacitacion | 3 | T9 | 44 | 47 | 0 | SI |

7. **Equipo y roles.** Analista/arquitecto, frontend, backend, full-stack y QA/DevOps (3 integrantes con roles múltiples).
8. **Costos.** Remite a `02-B2-presupuesto-coffeecol.xlsx`.
9. **Riesgos.** Contingencia = suma de valores esperados = **1810000 COP** (coincide con B2).

| N.º | Riesgo | Causa | Prob. | Impacto (COP) | Valor esperado (COP) | Respuesta |
|---|---|---|---|---|---|---|
| R1 | Cambio de alcance del cliente | Requisitos volatiles | 15 % | $4.000.000 | $600.000 | Mitigar |
| R2 | Caida o cambio de condiciones de Firebase Auth | Dependencia externa | 10 % | $5.000.000 | $500.000 | Mitigar |
| R3 | Retraso en entrega de catalogo/imagenes | Disponibilidad del cliente | 20 % | $1.500.000 | $300.000 | Mitigar |
| R4 | Falla de hardware/VPS | Infraestructura | 10 % | $1.500.000 | $150.000 | Transferir |
| R5 | Vulnerabilidad de seguridad | Codigo/dependencias | 5 % | $2.000.000 | $100.000 | Mitigar |
| R6 | Rotacion o ausencia de un integrante | Equipo de 3 | 20 % | $800.000 | $160.000 | Aceptar |

10. **Garantías y soporte.** 6 meses de garantía correctiva; incidentes críticos atendidos en 4 h o menos.
11. **Condiciones comerciales y propiedad intelectual.** Pago 50/25/25 por hitos; cesión de derechos patrimoniales al cliente tras pago total (Ley 23 de 1982), derechos morales conservados; datos personales según Ley 1581 de 2012.
12. **Vigencia y anexos.** Oferta vigente 30 días. Anexos: fichas P1, presupuesto B2, ANS B6.
