"""Confere os valores de referencia e as bases do projeto (Unidade 9, atividade 4).

Uso, na raiz do repositorio:  python "Unidade 9/validar_entrega.py"
Precisa apenas de pandas. Termina com codigo 1 se algo nao bater.
"""
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
BRUTO = RAIZ / "dados_brutos" / "acidentes2025.csv"
TRATADOS = RAIZ / "Unidade 4" / "dados_tratados"
PROIBIDAS = ["mortos", "feridos", "feridos_leves", "feridos_graves", "total_vitimas",
             "indice_gravidade", "acidente_grave", "classificacao_acidente",
             "ilesos", "ignorados", "pessoas"]
falhas = []


def conferir(nome, obtido, esperado):
    ok = obtido == esperado
    print(f"[{'OK' if ok else 'FALHA'}] {nome}: {obtido} (esperado {esperado})")
    if not ok:
        falhas.append(nome)


def ler(caminho):
    try:
        return pd.read_csv(caminho, sep=";", encoding="utf-8-sig", low_memory=False)
    except UnicodeDecodeError:
        return pd.read_csv(caminho, sep=";", encoding="latin-1", low_memory=False)


print("== Base bruta: valores de referencia do dashboard ==")
df = ler(BRUTO)
fatal = df["mortos"] >= 1
conferir("acidentes", len(df), 72529)
conferir("fatais", int(fatal.sum()), 5210)
conferir("% fatal", round(fatal.mean() * 100, 2), 7.18)
conferir("mortos", int(df["mortos"].sum()), 6043)
conferir("vitimas", int(df[["mortos", "feridos_leves", "feridos_graves"]].sum().sum()), 89593)
conferir("id unico", bool(df["id"].is_unique), True)

mes = pd.to_datetime(df["data_inversa"], format="mixed").dt.month
def texto(col):
    return df[col].astype(str).str.strip().str.casefold()
filtros = [
    ("UF = MG", texto("uf") == "mg", 9570, 647, 6.76),
    ("UF = MA", texto("uf") == "ma", 1262, 236, 18.70),
    ("Colisao frontal", texto("tipo_acidente") == "colisão frontal", 4739, 1396, 29.46),
    ("Atropelamento de pedestre", texto("tipo_acidente") == "atropelamento de pedestre", 3057, 902, 29.51),
    ("Plena noite", texto("fase_dia") == "plena noite", 24781, 2522, 10.18),
    ("Maio", mes == 5, 6096, 504, 8.27),
]
for nome, mascara, n, f, pct in filtros:
    obtido = (int(mascara.sum()), int(fatal[mascara].sum()),
              round(float(fatal[mascara].mean()) * 100, 2))
    conferir(nome, obtido, (n, f, pct))

print("\n== Base analitica ==")
analitica = ler(TRATADOS / "base_analitica_prf_2025.csv")
conferir("linhas", len(analitica), 72529)
conferir("fatais", int(analitica["acidente_fatal"].sum()), 5210)
conferir("km nulos", int(pd.to_numeric(analitica["km"], errors="coerce").isna().sum()), 0)
conferir("colunas", len(analitica.columns), 44)
conferir("id unico", bool(analitica["id"].is_unique), True)

print("\n== Base modelavel (sem leakage) ==")
modelavel = ler(TRATADOS / "base_modelavel_prf_2025.csv")
conferir("linhas", len(modelavel), 72529)
conferir("colunas proibidas", sorted(set(modelavel.columns) & set(PROIBIDAS)), [])
conferir("fatais", int(modelavel["acidente_fatal"].sum()), 5210)
conferir("colunas", len(modelavel.columns), 19)

print(f"\n{len(falhas)} falha(s).")
sys.exit(1 if falhas else 0)
