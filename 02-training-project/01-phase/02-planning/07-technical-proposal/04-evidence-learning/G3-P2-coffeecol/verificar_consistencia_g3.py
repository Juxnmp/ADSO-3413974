# -*- coding: utf-8 -*-
"""
Verificador automático de coherencia técnica y financiera para Guía 3 (G3-P1 y G3-P2 · CoffeeCol · Variante B).
Audita:
  - Presencia de archivos obligatorios de P1 y P2
  - Fórmulas vivas (sin totales pegados) en A6, B1 y B2
  - Suma exacta de pesos = 100 % en las dos matrices ponderadas de B1
  - Coherencia 100 % entre cifras de A6, B1, B2, B3 y B6
  - Longitud exacta del PDF de la Propuesta Técnica B3 (6 a 12 páginas) y presentación B4 (8 a 12 diapositivas)
Autor: @Juxnmp · Ficha 3413974 · ADSO
"""
import os, re, sys
import openpyxl, fitz

P2 = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(os.path.dirname(P2), "G3-P1-coffeecol")

oks, fails = [], []
def chk(name, cond, detail=""):
    (oks if cond else fails).append(name if cond else f"{name} -> {detail}")

def rd(base, fn):
    return open(os.path.join(base, fn), encoding="utf-8").read()

# 1. Archivos P1
for fn in [
    "README.md",
    "01-A1-A2-formato-y-fichas-tecnicas.md",
    "02-A3-referente-tecnico-normativo.md",
    "03-A4-dimensionamiento-licencias.md",
    "04-A5-estimacion-condiciones-tecnicas.md",
    "05-A6-estimacion-economica-preliminar.md",
    "05-A6-estimacion-economica-coffeecol.xlsx",
]:
    chk(f"G3-P1: existe {fn}", os.path.exists(os.path.join(P1, fn)), fn)

# 2. Mínimos P1
a12 = rd(P1, "01-A1-A2-formato-y-fichas-tecnicas.md")
chk("G3-P1 A2: 4 fichas técnicas (FT-SW-01, FT-SW-02, FT-HW-01, FT-HW-02)",
    all(f in a12 for f in ("FT-SW-01", "FT-SW-02", "FT-HW-01", "FT-HW-02")))
chk("G3-P1 A2: actualiza motor de producción a MariaDB 11.4 LTS", "MariaDB 11.4 LTS" in a12)

a3 = rd(P1, "02-A3-referente-tecnico-normativo.md")
chk("G3-P1 A3: incluye 4 referentes obligatorios (1581, 23, 351, ISO 25010)",
    all(k in a3 for k in ("1581 de 2012", "23 de 1982", "351 de 1993", "25010")))
chk("G3-P1 A3: separa normativa interna de normatividad legal", "CoffeeCol_Normativa.docx" in a3)

a4 = rd(P1, "03-A4-dimensionamiento-licencias.md")
chk("G3-P1 A4: >= 5 dependencias de composer.json/frontend auditadas",
    all(d in a4 for d in ("firebase/php-jwt", "vlucas/phpdotenv", "kreait/firebase-php", "lcobucci/jwt", "Bootstrap", "Chart.js")))

# 3. Excel A6 fórmulas vivas
wb_a6 = openpyxl.load_workbook(os.path.join(P1, "05-A6-estimacion-economica-coffeecol.xlsx"), data_only=False)
ws_a6_th = wb_a6["2_Talento_Humano_10_Modulos"]
ws_a6_c  = wb_a6["3_Estimacion_12_y_36_Meses"]
chk("G3-P1 A6: fórmulas PERT vivas en los 10 módulos", all(str(ws_a6_th[f"G{r}"].value).startswith("=") for r in range(3, 13)))
chk("G3-P1 A6: fórmulas vivas de subtotal, contingencia, IVA y total a 12 y 36 meses",
    all(str(ws_a6_c[cell].value).startswith("=") for cell in ("I13", "J13", "I15", "J15", "I16", "J16", "I17", "J17")))

# 4. Archivos P2
for fn in [
    "01-B1-comparativo-proveedores.md",
    "01-B1-comparativo-proveedores.xlsx",
    "02-B2-presupuesto-coffeecol.md",
    "02-B2-presupuesto-coffeecol.xlsx",
    "03-B3-propuesta-tecnica-v1.0.md",
    "03-B3-propuesta-tecnica-v1.0.docx",
    "03-B3-propuesta-tecnica-v1.0.pdf",
    "03-B3-diagrama-despliegue-coffeecol.svg",
    "03-B3-diagrama-despliegue-coffeecol.png",
    "04-B4-presentacion-guion-10-min.md",
    "04-B4-presentacion-negociacion.pdf",
    "05-B5-acta-validacion.md",
    "06-B6-contrato-terminos-referencia-ans.md",
    "07-B7-propuesta-v1.1-control-cambios.md",
    "07-B7-propuesta-v1.1-control-cambios.docx",
    "07-B7-propuesta-v1.1-control-cambios.pdf",
    "README.md",
]:
    chk(f"G3-P2: existe {fn}", os.path.exists(os.path.join(P2, fn)), fn)

# 5. Excel B1 pesos = 100 % y fórmulas TCO 36 meses
wb_b1 = openpyxl.load_workbook(os.path.join(P2, "01-B1-comparativo-proveedores.xlsx"), data_only=False)
for sheet_name in ("1_Cat1_VPS_Cloud", "2_Cat2_Portatiles_2_Sedes"):
    ws = wb_b1[sheet_name]
    peso_sum = round(sum(ws[f"B{r}"].value for r in range(3, 8)), 4)
    chk(f"G3-P2 B1 ({sheet_name}): pesos suman exactamente 100 %", peso_sum == 1.0, str(peso_sum))
    chk(f"G3-P2 B1 ({sheet_name}): fórmulas de TCO a 36 m y puntaje ponderado",
        str(ws["D8"].value).startswith("=") and str(ws["D16"].value).startswith("=") and str(ws["F16"].value).startswith("="))

# 6. Excel B2 fórmulas vivas + margen + IVA + contingencia ligada a 7 riesgos v1.1
wb_b2 = openpyxl.load_workbook(os.path.join(P2, "02-B2-presupuesto-coffeecol.xlsx"), data_only=False)
ws_b2 = wb_b2["2_Presupuesto_SW_HW"]
ws_r  = wb_b2["1_Riesgos_Contingencia"]
chk("G3-P2 B2: 7 riesgos (R1..R7) con fórmulas EMV en 1_Riesgos_Contingencia",
    all(str(ws_r[f"F{r}"].value).startswith("=") for r in range(3, 10)))
chk("G3-P2 B2: contingencia ligada por fórmula a 1_Riesgos_Contingencia",
    "1_Riesgos_Contingencia" in str(ws_b2["J14"].value))
chk("G3-P2 B2: precio de venta usa margen sobre precio =Costo/(1-margen)",
    str(ws_b2["J17"].value) == "=J15/(1-I16)", str(ws_b2["J17"].value))
chk("G3-P2 B2: IVA 19 % aplicado al final sobre precio de venta",
    str(ws_b2["J18"].value) == "=J17*I18" and str(ws_b2["J19"].value) == "=J17+J18")

# 7. Páginas de B3 PDF (6 a 12) y Diapositivas de B4 PDF (8 a 12)
pdf_b3 = fitz.open(os.path.join(P2, "03-B3-propuesta-tecnica-v1.0.pdf"))
p_b3 = len(pdf_b3); pdf_b3.close()
chk("G3-P2 B3: PDF tiene entre 6 y 12 páginas", 6 <= p_b3 <= 12, f"{p_b3} páginas")

pdf_b4 = fitz.open(os.path.join(P2, "04-B4-presentacion-negociacion.pdf"))
p_b4 = len(pdf_b4); pdf_b4.close()
chk("G3-P2 B4: Presentación tiene entre 8 y 12 diapositivas", 8 <= p_b4 <= 12, f"{p_b4} diapositivas")

# 8. Coherencia v1.0 ($43.482.600 en B3/B4) y v1.1 ($45.267.600 propagado en A6, B2, B5, B6 y B7)
for fn in ("03-B3-propuesta-tecnica-v1.0.md", "04-B4-presentacion-guion-10-min.md"):
    chk(f"G3-P2 v1.0: {fn} mantiene línea base $43.482.600", "43.482.600" in rd(P2, fn))

for fn in ("02-B2-presupuesto-coffeecol.md", "05-B5-acta-validacion.md", "06-B6-contrato-terminos-referencia-ans.md", "07-B7-propuesta-v1.1-control-cambios.md"):
    chk(f"G3-P2 v1.1: {fn} propaga oferta v1.1 $45.267.600", "45.267.600" in rd(P2, fn))

chk("G3-P1↔P2 v1.1: A6 propaga oferta v1.1 $45.267.600 y 10 h/mes",
    "45.267.600" in rd(P1, "05-A6-estimacion-economica-preliminar.md") and "10 h/mes" in rd(P1, "05-A6-estimacion-economica-preliminar.md"))

b5_txt = rd(P2, "05-B5-acta-validacion.md")
chk("G3-P2 B5: acta fechada 2026-12-02 con >= 4 sugerencias y >= 1 rechazada",
    "2026-12-02" in b5_txt and all(s in b5_txt for s in ("S-01", "S-02", "S-03", "S-04")) and "Rechazada" in b5_txt)

b7_txt = rd(P2, "07-B7-propuesta-v1.1-control-cambios.md")
chk("G3-P2 B7: v1.1 refleja R7 ($2.280.000), 10 h/mes y pagos 40/30/30",
    all(k in b7_txt for k in ("R7", "2.280.000", "10 h/mes", "40/30/30")))

b3_txt = rd(P2, "03-B3-propuesta-tecnica-v1.0.md")
chk("G3-P2 B3: contiene las 12 secciones obligatorias", all(f"## {n}." in b3_txt for n in range(1, 13)))
chk("G3-P2 B3: contiene 10 tareas EDT (T1..T10) y 6 riesgos (R1..R6)",
    all(f"**T{n}**" in b3_txt for n in range(1, 11)) and all(f"**R{n}**" in b3_txt for n in range(1, 7)))

print(f"CHEQUEOS G3 OK: {len(oks)}")
print(f"FALLAS G3: {len(fails)}")
for f in fails:
    print("  FALLA:", f)
sys.exit(1 if fails else 0)
