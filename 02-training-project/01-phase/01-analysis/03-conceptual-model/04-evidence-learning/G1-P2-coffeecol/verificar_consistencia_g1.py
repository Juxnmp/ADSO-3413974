# -*- coding: utf-8 -*-
"""
Verificador automático de consistencia para Guía 1 (G1-P1 y G1-P2 · CoffeeCol / Tantico Café).
Autor: @Juxnmp · Ficha 3413974 · ADSO
"""
import os, re, sys

P2_DIR = os.path.dirname(os.path.abspath(__file__))
P1_DIR = os.path.join(os.path.dirname(P2_DIR), "G1-P1-coffeecol")

def read_text(base, fname):
    with open(os.path.join(base, fname), encoding="utf-8") as f:
        return f.read()

oks, fails = [], []
def chk(name, cond, detail=""):
    if cond:
        oks.append(name)
    else:
        fails.append(f"{name} -> {detail}")

# 1. Verificar archivos de G1-P1
p1_files = [
    "README.md",
    "01-caracterizacion-y-metodologia.md",
    "02-plan-actividades-analisis.md",
    "03-matriz-requisito-caso-uso.md",
    "04-diagrama-casos-uso.md",
    "04-diagrama-casos-uso.drawio",
    "04-diagrama-casos-uso.svg",
    "04-diagrama-casos-uso.png",
]
for fn in p1_files:
    chk(f"G1-P1: existe {fn}", os.path.exists(os.path.join(P1_DIR, fn)), fn)

m_p1 = read_text(P1_DIR, "03-matriz-requisito-caso-uso.md")
rfs_p1 = set(re.findall(r"\*\*(RF-\d{3})\*\*", m_p1))
chk("G1-P1: matriz cubre 54 de 54 RF (100 %)", len(rfs_p1) == 54, f"Encontrados: {len(rfs_p1)}")

rnfs_p1 = set(re.findall(r"RNF-\d{3}", m_p1))
chk("G1-P1: sección de distinción RNF documentada", len(rnfs_p1) >= 10, f"Encontrados: {len(rnfs_p1)}")

d_p1 = read_text(P1_DIR, "04-diagrama-casos-uso.md")
chk("G1-P1: >= 8 casos de uso en diagrama", len(set(re.findall(r"CU-\d{2}", d_p1))) >= 12)
chk("G1-P1: incluye relaciones <<include>> y <<extend>>", "<<include>>" in d_p1 and "<<extend>>" in d_p1)

# 2. Verificar archivos de G1-P2
p2_files = [
    "README.md",
    "01-diagramas-actividades.md",
    "01-diagramas-actividades.drawio",
    "01-actividad-checkout-cu03.svg",
    "01-actividad-checkout-cu03.png",
    "01-actividad-canje-puntos-cu05.svg",
    "01-actividad-canje-puntos-cu05.png",
    "02-plantillas-casos-uso-extendidas.md",
    "03-modelo-dominio.md",
    "03-modelo-dominio.drawio",
    "03-modelo-dominio.svg",
    "03-modelo-dominio.png",
    "04-modelo-entidad-relacion.md",
    "04-modelo-entidad-relacion.drawio",
    "04-modelo-entidad-relacion.svg",
    "04-modelo-entidad-relacion.png",
    "05-prototipo-mockups.md",
    "06-lista-chequeo-y-registro-ajustes.md",
    "07-informe-analisis.md",
    "08-matriz-trazabilidad.md",
]
for fn in p2_files:
    chk(f"G1-P2: existe {fn}", os.path.exists(os.path.join(P2_DIR, fn)), fn)

m_p2 = read_text(P2_DIR, "08-matriz-trazabilidad.md")
rfs_p2 = set(re.findall(r"\*\*(RF-\d{3})\*\*", m_p2))
chk("G1-P2: matriz Anexo C cubre 54 de 54 RF (100 %)", len(rfs_p2) == 54, f"Encontrados: {len(rfs_p2)}")

pl_p2 = read_text(P2_DIR, "02-plantillas-casos-uso-extendidas.md")
chk("G1-P2: >= 3 plantillas extendidas de casos de uso", len(re.findall(r"CU-0[135]", pl_p2)) >= 3)

md_p2 = read_text(P2_DIR, "03-modelo-dominio.md")
mermaid_md = "\n".join(re.findall(r"```mermaid(.*?)```", md_p2, re.S))
chk("G1-P2: modelo de dominio sin llaves foráneas (sin _id) ni métodos", "_id" not in mermaid_md and "()" not in mermaid_md)

mer_p2 = read_text(P2_DIR, "04-modelo-entidad-relacion.md")
chk("G1-P2: MER documenta las 10 entidades", len(set(re.findall(r"\b(USUARIOS|USUARIO_DIRECCIONES|CATEGORIAS_PRODUCTO|PRODUCTOS|USUARIO_FAVORITOS|PEDIDOS|PEDIDO_ITEMS|RECOMPENSAS|PUNTOS_HISTORIAL|ADMIN)\b", mer_p2))) == 10)

print(f"CHEQUEOS G1 OK: {len(oks)}")
print(f"FALLAS G1: {len(fails)}")
for f in fails:
    print("  FALLA:", f)
sys.exit(1 if fails else 0)
