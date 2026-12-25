# Atividade Prática 5: EDA versus Regras da Árvore
# Compara os achados da análise exploratória (uma variável por vez) com as regras da árvore
# (combinações de variáveis) e separa associação, hipótese e causalidade.
#
# Entradas: dados_brutos/acidentes2025.csv e regras_arvore_ranking.py (Atividade 4), na mesma pasta
# Saídas:   eda_taxas.csv, top5_regras.csv, quadro_eda_vs_arvore.csv

import runpy
import pandas as pd

# Reaproveita a Atividade 4: base limpa (df), taxa global e o ranking de regras
ap4 = runpy.run_path(__file__.replace("eda_vs_regras.py", "regras_arvore_ranking.py"))
df, taxa_global, ranking = ap4["df"], ap4["taxa_global"], ap4["ranking"]

# ---------------------------------------------------------------
# 1. Recuperar os principais achados da EDA (Módulo 5)
# ---------------------------------------------------------------
# Taxa de fatais e Lift de cada categoria, isoladamente. Mínimo de 500 registros
# para não destacar categorias pequenas com taxa alta por acaso.
def taxa_por_categoria(coluna, minimo=500):
    g = df.groupby(coluna)["acidente_fatal"].agg(registros="size", fatais="sum", taxa="mean")
    g["lift"] = g["taxa"] / taxa_global
    return g[g["registros"] >= minimo].sort_values("taxa", ascending=False)

VARIAVEIS_EDA = ["tipo_acidente", "causa_acidente", "uso_solo", "tipo_pista", "fase_dia",
                 "faixa_horaria", "dia_semana", "condicao_metereologica", "uf", "br_formatada"]
eda = pd.concat({c: taxa_por_categoria(c).head(5) for c in VARIAVEIS_EDA}, names=["variavel", "categoria"])
eda.round(4).to_csv("eda_taxas.csv", sep=";", decimal=",", encoding="utf-8-sig")

# Recortes que ajudam a comparar com as regras (taxa de fatais dentro de cada tipo de acidente)
def taxa_cruzada(tipo, coluna):
    sub = df[df["tipo_acidente"] == tipo]
    return sub.groupby(coluna)["acidente_fatal"].agg(registros="size", taxa="mean")

for tipo in ["COLISÃO FRONTAL", "ATROPELAMENTO DE PEDESTRE"]:
    for coluna in ["uso_solo", "fase_dia", "tipo_pista"]:
        print(f"\n{tipo} x {coluna}\n", taxa_cruzada(tipo, coluna).round(3))

# ---------------------------------------------------------------
# 2. Listar as 5 principais regras por Lift (ranking da Atividade 4)
# ---------------------------------------------------------------
top5 = ranking.head(5)
top5[["posicao", "folha", "regra_analitica", "registros", "cobertura", "confianca", "lift"]] \
    .round(4).to_csv("top5_regras.csv", index=False, sep=";", decimal=",", encoding="utf-8-sig")
print("\n", top5[["posicao", "folha", "regra_analitica", "lift"]].round(2).to_string(index=False))

# ---------------------------------------------------------------
# 3. Comparar as variáveis recorrentes
# ---------------------------------------------------------------
# Conta em quantas das 5 regras cada VARIÁVEL aparece. Atenção: variável não é categoria.
# uso_solo aparece nas 5, mas o trecho rural (NÃO) só nas regras 1, 2 e 3; as regras 4 e 5 são urbanas.
variaveis_por_regra = [{c.split(" ")[0] for c in regra.split(" E ")} for regra in top5["regra"]]
recorrencia = (pd.Series([v for vs in variaveis_por_regra for v in vs]).value_counts()
               .rename("nº de regras (de 5)"))
print("\n", recorrencia.to_string())
rural = [p for p, r in zip(top5["posicao"], top5["regra"]) if "uso_solo = NÃO" in r]
print("Regras com trecho rural:", rural)

# ---------------------------------------------------------------
# 4. Convergências e divergências
# ---------------------------------------------------------------
# Divergência: categorias com Lift alto na EDA cuja variável não aparece em nenhuma das 5 regras
nas_regras = set(recorrencia.index)
divergencias = [(c, cat, r["taxa"], r["lift"]) for c in ["uf", "br_formatada", "condicao_metereologica",
                "dia_semana", "faixa_horaria", "tipo_pista"]
                for cat, r in taxa_por_categoria(c).head(1).iterrows() if c not in nas_regras]
print("\nSó na EDA:\n", pd.DataFrame(divergencias, columns=["variável", "categoria", "taxa", "lift"]).round(3))

# ---------------------------------------------------------------
# 5. Quadro comparativo e síntese: ver "eda_vs_regras.pdf"
# ---------------------------------------------------------------
