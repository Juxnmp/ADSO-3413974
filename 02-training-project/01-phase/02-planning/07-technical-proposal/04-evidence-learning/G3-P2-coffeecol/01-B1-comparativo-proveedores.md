# B1 · Análisis Comparativo de Proveedores (2 Categorías × 3 Alternativas Reales) · CoffeeCol / Tantico Café

**Competencia 220501094 · RAP 593062 · Criterio C1 (Peso 15)**  
**Libro de cálculo con fórmulas vivas (Matriz Ponderada + TCO 36 meses):** [`01-B1-comparativo-proveedores.xlsx`](./01-B1-comparativo-proveedores.xlsx)  
**Variante del escenario:** Variante B (`120` usuarios totales, `30` concurrentes, `2` sedes: Neiva y Pitalito, `99,5 %` disponibilidad, TRM `$4.000 COP/USD`)  
**Fecha de consulta y verificación de precios en fuentes públicas:** `2026-12-03`

Todas las alternativas de cada categoría se evalúan estrictamente contra las **mismas fichas técnicas y cantidades del Producto 1** (`FT-HW-01`: 1 instancia VPS ≥ 2 vCPU, ≥ 4 GB RAM, ≥ 80 GB SSD, ≥ 2 TB transferencia, SLA ≥ 99,5 %, backups diarios; y `FT-HW-02`: 2 portátiles para las 2 sedes, ≥ 16 GB RAM, ≥ 512 GB SSD NVMe, pantalla FHD, Windows 11 OEM).

---

## 1. Categoría 1 · Infraestructura Servidor VPS Cloud (`FT-HW-01`)

### 1.1 Alternativas Reales Verificadas en el Mercado (`2026-12-03`)

| Alternativa | Especificación Normalizada (`FT-HW-01`) | Precio Mensual Público (USD) | Costo Mensual (COP · TRM $4.000) | Costo 36 Meses VPS + Backups (COP) | Evidencia Oficial (URL y Fecha) |
|---|---|---:|---:|---:|---|
| **A1 (GANADORA): Akamai Connected Cloud / Linode — Shared CPU 4 GB + Linode Backups** | 2 vCPU, 4 GB RAM, 80 GB SSD, 4 TB transferencia, IPv4 incluida, región Miami / US-East (~65 ms a Colombia), SLA **99,99 %**, backups automáticos diarios/semanales | `$24,00` base + `$5,00` backups = **`$29,00 USD`** | **`$116.000 COP`** | **`$4.176.000 COP`** | https://www.linode.com/pricing/ (consultado `2026-12-03`) |
| **A2 (MEJOR DESCARTADA): DigitalOcean — Basic Droplet Regular 4 GB + Daily Backups (30 %)** | 2 vCPU, 4 GB RAM, 80 GB SSD, 4 TB transferencia, IPv4 incluida, región NYC/Atlanta, SLA **99,99 %**, backups diarios (+30 % sobre base) | `$24,00` base + `$7,20` daily backups = **`$31,20 USD`** | **`$124.800 COP`** | **`$4.492.800 COP`** | https://www.digitalocean.com/pricing/droplets (consultado `2026-12-03`) |
| **A3 (DESCARTADA): AWS Lightsail — Linux/Unix 4 GB Bundle + Snapshots Automáticos** | 2 vCPU, 4 GB RAM, 80 GB SSD, 4 TB transferencia, IPv4 incluida, región `us-east-1`, SLA **99,95 %**, snapshots automáticos estimados (`~$6,00 USD/mes` con retención) | `$24,00` base + `$6,00` snapshots = **`$30,00 USD`** | **`$120.000 COP`** | **`$4.320.000 COP`** | https://aws.amazon.com/lightsail/pricing/ (consultado `2026-12-03`) |

### 1.2 Matriz de Evaluación Ponderada (5 Criterios · Suma de Pesos = `100 %` · Escala 1,0 a 5,0)

| Criterio de Evaluación | Peso (%) | Akamai/Linode (Puntaje / Pond.) | DigitalOcean (Puntaje / Pond.) | AWS Lightsail (Puntaje / Pond.) | Justificación Técnica de los Puntajes |
|---|---:|---:|---:|---:|---|
| 1. Costo Total de Propiedad (TCO 36 meses incl. backups) | **30 %** | `5,0` (`1,50`) | `4,4` (`1,32`) | `4,6` (`1,38`) | Linode ofrece tarifa fija de `$5 USD/mes` para backups (frente a `$7,20` de DigitalOcean y costo variable por GB en Lightsail). |
| 2. Especificaciones técnicas vs. `FT-HW-01` | **25 %** | `4,8` (`1,20`) | `4,8` (`1,20`) | `4,7` (`1,18`) | Las tres cumplen exactamente `2 vCPU / 4 GB RAM / 80 GB SSD / 4 TB`; Linode y DO ofrecen red de 40 Gbps internos y consola sencilla. |
| 3. Disponibilidad SLA y respaldo automático (`RPO`/`RTO`) | **20 %** | `4,9` (`0,98`) | `4,9` (`0,98`) | `4,6` (`0,92`) | Linode y DigitalOcean garantizan **99,99 % SLA** (superando el 99,5 % de la Variante B) con restauración en 1 clic; Lightsail tiene 99,95 %. |
| 4. Latencia a Colombia y estabilidad de red | **15 %** | `4,9` (`0,74`) | `4,6` (`0,69`) | `4,7` (`0,71`) | Akamai/Linode dispone de centro de datos en **Miami (US-MIA)**, punto de interconexión submarino directo con Colombia (~65 ms). |
| 5. Facilidad de administración y facturación predecible | **10 %** | `4,8` (`0,48`) | `4,9` (`0,49`) | `4,0` (`0,40`) | DO y Linode tienen facturación plana sin sorpresas; AWS requiere configuración adicional de IAM, VPC peering y facturación por GB de snapshot. |
| **TOTAL PONDERADO** | **100 %** | **`4,90 / 5,00`** | **`4,68 / 5,00`** | **`4,58 / 5,00`** | **Ganadora: Akamai Connected Cloud / Linode 4 GB + Backups** |

### 1.3 Comparativo TCO a 36 Meses (Ganadora vs. Mejor Descartada — Hoja `1_Cat1_VPS_Cloud`)

| Rubro TCO (36 meses, sin IVA) | Akamai/Linode 4 GB (Ganadora) | DigitalOcean 4 GB (Mejor Descartada) | Diferencia |
|---|---:|---:|---:|
| Instancia VPS Base (36 meses × `$24 USD` × `$4.000`) | `$3.456.000` | `$3.456.000` | `$0` |
| Servicio de Backups Automáticos (36 meses) | `$720.000` (`$5 USD/mes`) | `$1.036.800` (`$7,20 USD/mes`) | `-$316.800` |
| Dominio `.co` + SSL Let's Encrypt (3 años × `$140.000`) | `$420.000` | `$420.000` | `$0` |
| Aprovisionamiento y endurecimiento inicial (único) | `$380.000` | `$380.000` | `$0` |
| **TCO TOTAL 36 MESES (COP, SIN IVA)** | **`$4.976.000 COP`** | **`$5.292.800 COP`** | **Ahorro `$316.800 COP`** |

**Recomendación y explicación de lo descartado (Categoría 1):** Se selecciona **Akamai Connected Cloud / Linode Shared CPU 4 GB + Backups** (`4,90 / 5,00`) por obtener el mejor balance entre latencia a Colombia (región Miami), SLA 99,99 % y menor TCO a 36 meses (`$4.976.000 COP`). Se descarta **DigitalOcean** (`4,68 / 5,00`) porque, con idénticas especificaciones físicas, sus backups diarios (30 %) encarecen el TCO en `$316.800 COP` a 36 meses; y se descarta **AWS Lightsail** (`4,58 / 5,00`) por su menor SLA (99,95 %), cobro variable de snapshots por GB y mayor complejidad operativa de aprovisionamiento para un equipo de 3 personas.

---

## 2. Categoría 2 · Estaciones de Trabajo Portátiles para 2 Sedes (`FT-HW-02`)

> **Convención fiscal (Anexo D):** En Colombia los comercios minoristas publican el precio final con IVA (19 %) incluido. Para evitar doble cobro de IVA al aplicar el 19 % al final del presupuesto `B2`, cada precio retail verificado se normaliza a su **base gravable sin IVA** (`Precio Retail / 1,19`) en la tabla y en el archivo `.xlsx`.

### 2.1 Alternativas Reales Verificadas en el Mercado Colombiano (`2026-12-03`)

| Alternativa (2 unidades · Neiva y Pitalito) | Especificación Normalizada (`FT-HW-02`) | Precio Público Retail c/u (IVA incl.) | Base sin IVA c/u (`÷ 1,19`) | Subtotal 2 Sedes sin IVA (COP) | Evidencia Oficial (URL y Fecha) |
|---|---|---:|---:|---:|---|
| **B1 (GANADORA): Lenovo IdeaPad Slim 3 15.3"** | Intel Core 5, **16 GB RAM**, **512 GB SSD NVMe**, 15.3" FHD, Windows 11 OEM | `$2.368.070 COP` | **`$1.990.000 COP`** | **`$3.980.000 COP`** | Alkosto Colombia: https://www.alkosto.com/computadores-tablet/computadores-portatiles/c/BI_104_ALKOS (consultado `2026-12-03`) |
| **B2 (MEJOR DESCARTADA): HP 15-fc0272la 15.6"** | AMD Ryzen 7 7730U, **16 GB RAM**, **512 GB SSD NVMe**, 15.6" FHD, Windows 11 OEM | `$2.599.000 COP` | **`$2.184.034 COP`** | **`$4.368.068 COP`** | HP Store / Éxito Colombia: https://www.hp.com/co-es/shop/portatiles.html (consultado `2026-12-03`) |
| **B3 (DESCARTADA): ASUS Vivobook S 15/16"** | Intel Core Ultra / Ryzen, **16 GB RAM**, **512 GB SSD NVMe**, FHD/OLED, Windows 11 OEM | `$3.299.000 COP` | **`$2.772.269 COP`** | **`$5.544.538 COP`** | ASUS Store Colombia: https://www.asus.com/co/laptops/for-home/vivobook/ (consultado `2026-12-03`) |

### 2.2 Matriz de Evaluación Ponderada (5 Criterios · Suma de Pesos = `100 %` · Escala 1,0 a 5,0)

| Criterio de Evaluación | Peso (%) | Lenovo IdeaPad Slim 3 (Puntaje / Pond.) | HP 15-fc0272la (Puntaje / Pond.) | ASUS Vivobook S (Puntaje / Pond.) | Justificación Técnica de los Puntajes |
|---|---:|---:|---:|---:|---|
| 1. Costo Total de Propiedad (TCO 36 meses × 2 sedes) | **30 %** | `5,0` (`1,50`) | `4,5` (`1,35`) | `3,6` (`1,08`) | Lenovo ofrece el menor costo de adquisición por 2 unidades (`$3.980.000` sin IVA), ahorrando `$388.068` frente a HP y `$1.564.538` frente a ASUS. |
| 2. Especificaciones técnicas vs. `FT-HW-02` | **25 %** | `4,7` (`1,18`) | `4,9` (`1,23`) | `4,9` (`1,23`) | Las 3 cumplen 16 GB RAM y 512 GB NVMe; HP (Ryzen 7) y ASUS tienen leve ventaja en CPU, aunque el sistema opera como aplicación web ligera. |
| 3. Garantía local en Colombia y soporte de repuestos | **20 %** | `4,8` (`0,96`) | `4,8` (`0,96`) | `4,4` (`0,88`) | Lenovo y HP poseen amplia red de centros de servicio autorizados en Colombia y cobertura directa en el Huila/Bogotá. |
| 4. Disponibilidad inmediata en retail nacional | **15 %** | `4,9` (`0,74`) | `4,6` (`0,69`) | `4,2` (`0,63`) | Alta rotación y despacho inmediato en Alkosto/Ktronix para las sedes de Neiva y Pitalito. |
| 5. Ergonomía, batería y durabilidad operativa | **10 %** | `4,6` (`0,46`) | `4,6` (`0,46`) | `4,8` (`0,48`) | Chasis liviano con teclado numérico completo útil para despacho de pedidos; ASUS destaca por acabado metálico. |
| **TOTAL PONDERADO** | **100 %** | **`4,83 / 5,00`** | **`4,69 / 5,00`** | **`4,30 / 5,00`** | **Ganadora: Lenovo IdeaPad Slim 3 15.3" (16 GB / 512 GB)** |

### 2.3 Comparativo TCO a 36 Meses (Ganadora vs. Mejor Descartada — Hoja `2_Cat2_Portatiles_2_Sedes`)

| Rubro TCO (2 equipos · 36 meses, sin IVA) | Lenovo IdeaPad Slim 3 (Ganadora) | HP 15-fc0272la (Mejor Descartada) | Diferencia |
|---|---:|---:|---:|
| Adquisición 2 portátiles (base sin IVA) | `$3.980.000` | `$4.368.068` | `-$388.068` |
| 2 Kits periféricos y bases refrigerantes | `$220.000` | `$220.000` | `$0` |
| Mantenimiento preventivo anual (2 sedes × 3 años × `$90.000`) | `$540.000` | `$540.000` | `$0` |
| Energía eléctrica estimada 36 meses (2 portátiles × `$12.000/mes`) | `$432.000` | `$432.000` | `$0` |
| **TCO TOTAL 36 MESES (2 SEDES · COP, SIN IVA)** | **`$5.172.000 COP`** | **`$5.560.068 COP`** | **Ahorro `$388.068 COP`** |

**Recomendación y explicación de lo descartado (Categoría 2):** Se selecciona **Lenovo IdeaPad Slim 3 15.3" (16 GB RAM, 512 GB SSD NVMe)** (`4,83 / 5,00`) con un TCO a 36 meses para las 2 sedes de `$5.172.000 COP` sin IVA. Se descarta **HP 15-fc0272la** (`4,69 / 5,00`) porque encarece el proyecto en `$388.068 COP` sin IVA por un procesador Ryzen 7 cuya potencia adicional no es requerida por el cliente web administrativo; y se descarta **ASUS Vivobook S** (`4,30 / 5,00`) por superar en más del 39 % el costo de adquisición (`+$1.564.538 COP` sin IVA) con características multimedia/OLED innecesarias para el punto de operación.
