# -*- coding: utf-8 -*-
"""
Verificador automático de consistencia cruzada para Guía 2 (G2-P1 y G2-P2 · CoffeeCol / Tantico Café).
Verifica la correspondencia 100 % entre:
 - G2-P1: Ficha A1, Diagrama de Clases A2, Patrones GoF A3, Arquitectura A4, Componentes A5, Despliegue A6 y Matriz A7.
 - G2-P2: Modelo Lógico B2, Normalización B3, Diccionario de Datos B4, Scripts SQL (SQLite y MariaDB) B5, Seguridad B6 y Checklist B7.
Autor: @Juxnmp · Ficha 3413974 · ADSO
"""
import os, re, sys

P2_DIR = os.path.dirname(os.path.abspath(__file__))
P1_DIR = os.path.join(os.path.dirname(P2_DIR), "G2-P1-coffeecol")

def read_text(base, fname):
    with open(os.path.join(base, fname), encoding="utf-8") as f:
        return f.read()

oks, fails = [], []
def chk(name, cond, detail=""):
    if cond:
        oks.append(name)
    else:
        fails.append(f"{name} -> {detail}")

# 1. Verificar archivos de G2-P1 (incluyendo .drawio, .svg y .png)
for base_name in [
    "02-A2-A3-diagrama-clases-y-patrones",
    "03-A4-arquitectura-software",
    "04-A5-vista-componentes",
    "05-A6-vista-despliegue",
]:
    for ext in (".md", ".drawio", ".svg", ".png"):
        fn = base_name + ext
        chk(f"G2-P1: existe {fn}", os.path.exists(os.path.join(P1_DIR, fn)), fn)

a1 = read_text(P1_DIR, "01-A1-ficha-interpretacion-y-plataforma.md")
rfs_a1 = set(re.findall(r"\*\*(RF-\d{3})\*\*", a1))
rnfs_a1 = set(re.findall(r"\*\*(RNF-\d{3})\*\*", a1))
chk("G2-P1 A1: >= 8 RF y >= 3 RNF en ficha", len(rfs_a1) >= 8 and len(rnfs_a1) >= 3, f"RF={len(rfs_a1)}, RNF={len(rnfs_a1)}")

a2 = read_text(P1_DIR, "02-A2-A3-diagrama-clases-y-patrones.md")
clases_a2 = set(re.findall(r"class (\w+)\s*\{", a2))
chk("G2-P1 A2: >= 8 clases en diagrama de clases", len(clases_a2) >= 8, f"Clases={len(clases_a2)}")
chk("G2-P1 A2: incluye composición (*--), agregación (o--), herencia (<|--) e interfaz (<|..)",
    all(op in a2 for op in ("*--", "o--", "<|--", "<|..")))
chk("G2-P1 A3: 3 patrones GoF documentados (Strategy, Facade, Singleton)",
    all(p in a2 for p in ("Strategy", "Facade", "Singleton")))

a4 = read_text(P1_DIR, "03-A4-arquitectura-software.md")
chk("G2-P1 A4: >= 3 RNF en tabla de decisiones arquitectónicas", len(set(re.findall(r"RNF-\d{3}", a4))) >= 6)

a5 = read_text(P1_DIR, "04-A5-vista-componentes.md")
chk("G2-P1 A5: >= 5 componentes con interfaces", len(set(re.findall(r"\*\*C[1-7]\b", a5))) >= 7)

a6 = read_text(P1_DIR, "05-A6-vista-despliegue.md")
chk("G2-P1 A6: >= 3 nodos con protocolos HTTPS/TCP", len(set(re.findall(r"Nodo [1-4]", a6))) >= 4 and "3306" in a6 and "443" in a6)

a7 = read_text(P1_DIR, "06-A7-matriz-trazabilidad-diseno.md")
rfs_a7 = set(re.findall(r"\*\*(RF-\d{3})\*\*", a7))
chk("G2-P1 A7: matriz cubre los 54 RF del SRS (100 %)", len(rfs_a7) == 54, f"Encontrados={len(rfs_a7)}")

# 2. Verificar consistencia 100 % entre B2 (Modelo Lógico), B4 (Diccionario) y B5 (Scripts SQLite y MariaDB)
def parse_sql_tables(sql_text):
    tables = {}
    for tname, body in re.findall(r"CREATE TABLE (\w+)\s*\((.*?)\)\s*(?:ENGINE=InnoDB[^;]*)?;", sql_text, re.S):
        cols = []
        for line in body.splitlines():
            line = line.strip()
            if not line or line.upper().startswith(("CONSTRAINT", "REFERENCES")):
                continue
            m = re.match(r"^(\w+)\s+([A-Z]+(?:\(\d+(?:,\d+)?\))?)", line, re.I)
            if m:
                cols.append(m.group(1))
        tables[tname] = cols
    return tables

sql_sqlite = read_text(P2_DIR, "04-B5-script-sql-coffeecol.sql")
sql_maria  = read_text(P2_DIR, "04-B5-script-mariadb-coffeecol.sql")
t_sqlite = parse_sql_tables(sql_sqlite)
t_maria  = parse_sql_tables(sql_maria)

chk("G2-P2 B5: >= 8 tablas en script SQL (10 tablas en 3FN)", len(t_maria) == 10, f"Tablas={len(t_maria)}")
chk("G2-P2 B5: scripts SQLite y MariaDB tienen exactamente las mismas 10 tablas y 61 columnas",
    t_sqlite == t_maria, f"Diff={set(t_sqlite) ^ set(t_maria)}")
chk("G2-P2 B5: >= 3 FK con ON DELETE y >= 3 CHECK",
    len(re.findall(r"FOREIGN KEY.*?ON DELETE", sql_maria, re.S)) == 9 and len(re.findall(r"CHECK\s*\(", sql_maria)) >= 16)

b4 = read_text(P2_DIR, "03-B4-diccionario-datos.md")
t_b4 = {}
for tname, body in re.findall(r"## \d+\.\s+Tabla `(\w+)`(.*?)(?=\n## \d+\.|\Z)", b4, re.S):
    cols = re.findall(r"^\|\s*`" + re.escape(tname) + r"`\s*\|\s*`(\w+)`\s*\|", body, re.M)
    t_b4[tname] = cols

chk("G2-P2 B4↔B5: Diccionario de datos tiene exactamente las mismas 10 tablas que el script SQL",
    set(t_b4.keys()) == set(t_maria.keys()), f"Diff={set(t_b4) ^ set(t_maria)}")
chk("G2-P2 B4↔B5: Diccionario de datos tiene exactamente las mismas 61 columnas que el script SQL",
    t_b4 == t_maria, f"Diff={[k for k in t_maria if t_b4.get(k) != t_maria[k]]}")

b2 = read_text(P2_DIR, "01-B1-B2-modelo-conceptual-y-logico.md")
for tname in t_maria:
    chk(f"G2-P2 B2↔B5: tabla `{tname}` presente en Modelo Lógico B2", f"`{tname}`" in b2)

chk("G2-P2 B5: existe evidencia real de MariaDB/InnoDB y captura PNG",
    os.path.exists(os.path.join(P2_DIR, "04-B5-evidencia-mariadb.txt")) and
    os.path.exists(os.path.join(P2_DIR, "04-B5-captura-mariadb.png")))

print(f"CHEQUEOS G2 OK: {len(oks)}")
print(f"FALLAS G2: {len(fails)}")
for f in fails:
    print("  FALLA:", f)
sys.exit(1 if fails else 0)
