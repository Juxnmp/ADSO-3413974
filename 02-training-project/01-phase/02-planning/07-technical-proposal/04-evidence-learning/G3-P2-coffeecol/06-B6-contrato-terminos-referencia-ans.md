# B6 · Lista de verificación de contrato, matriz de términos de referencia y ANS

## (a) Lista de verificación para el contrato (12 elementos)
| # | Elemento | Sección de la propuesta B3 donde se cumple |
|---|---|---|
| 1 | Partes | 12 (anexos) y portada |
| 2 | Objeto | 1 y 2 |
| 3 | Alcance | 3 |
| 4 | Valor | 8 (B2) |
| 5 | Forma e hitos de pago (50/25/25) | 11 |
| 6 | Plazos | 6 |
| 7 | Entregables | 3 y 5 |
| 8 | Criterios de aceptación | 12 (ANS) |
| 9 | Garantías | 10 |
| 10 | Propiedad intelectual y titularidad | 11 |
| 11 | Confidencialidad y datos personales | 11 |
| 12 | ANS, terminación y vigencia | 12 |

## (b) Matriz de cumplimiento de términos de referencia (simulados por el autor)
| # | Requisito del cliente (simulado) | Cumple / Parcial / No cumple | Evidencia |
|---|---|---|---|
| 1 | Catálogo con 5 categorías | Cumple | RF-006, RF-007 |
| 2 | Checkout con recálculo en servidor | Cumple | RNF-006 |
| 3 | Login Google y enlace mágico | Cumple | RF-023, RF-024 |
| 4 | Pago en línea con pasarela | No cumple | Excluido en B3 §3 |
| 5 | Panel con reportes CSV/PDF | Cumple | RF-051 a RF-054 |
| 6 | Operación en 2 sedes | Parcial | Despliegue único centralizado; sedes por navegador |

## (c) ANS (3 métricas)
| Métrica | Valor | Ventana | Fuente de medición | Compensación |
|---|---|---|---|---|
| Disponibilidad | ≥ 99,5 % | Mensual | Monitoreo externo cada 60 s | 5 % del soporte mensual por cada 0,5 punto bajo el umbral |
| Tiempo de respuesta del catálogo | ≤ 3,0 s (percentil 95) | Mensual | Pruebas sintéticas | Corrección sin costo en 5 días hábiles |
| RPO / RTO | ≤ 24 h / ≤ 30 min | Por incidente | Registro de backups y simulacro mensual | Servicio extra de restauración sin costo |
