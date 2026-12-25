# Atividade Prática 4: Extrair e Ranquear Regras
# Passos: extrair as regras das folhas, calcular as métricas, filtrar, ordenar e interpretar.
#
# Entradas: dados_brutos/acidentes2025.csv
# Saídas:   regras_todas.csv (as 14 folhas) e regras_ranqueadas.csv (produto da atividade)

from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier

# ---------------------------------------------------------------
# Preparo e treino da árvore (iguais às Atividades 2 e 3)
# ---------------------------------------------------------------
CAMINHO = Path(__file__).resolve().parents[2] / "dados_brutos" / "acidentes2025.csv"
COBERTURA_MINIMA = 0.01   # definida ANTES de ver os resultados: 1% da base (~725 acidentes)
SEED = 42

# ---------------------------------------------------------------
# Preparo (igual à Atividade 2; explicado em detalhe lá)
# ---------------------------------------------------------------
df = pd.read_csv(CAMINHO, sep=";", encoding="utf-8-sig", decimal=",", low_memory=False).drop_duplicates()
for c in df.select_dtypes(exclude=["number", "datetime"]).columns:
    df[c] = df[c].astype("string").str.strip().str.upper().replace({"": pd.NA}).fillna("IGNORADO")
df["mes"] = pd.to_datetime(df["data_inversa"], errors="coerce").dt.month
hora = pd.to_datetime(df["horario"], format="%H:%M:%S", errors="coerce").dt.hour
df["faixa_horaria"] = hora.apply(lambda h: "IGNORADO" if pd.isna(h)
                                 else f"{int(h // 3) * 3:02d}H-{int(h // 3) * 3 + 2:02d}H")
df["br_formatada"] = df["br"].apply(lambda v: "BR-IGNORADA" if pd.isna(v) or v == 0 else f"BR-{int(v):03d}")
df["tracado_principal"] = df["tracado_via"].str.split(";").str[0]
df["acidente_fatal"] = (df["mortos"].fillna(0) >= 1).astype(int)

# As 13 variáveis aprovadas na auditoria (Atividade 1); nenhuma derivada do desfecho
X_COLS = ["uf", "br_formatada", "mes", "dia_semana", "faixa_horaria", "fase_dia",
          "condicao_metereologica", "tipo_pista", "tracado_principal", "uso_solo",
          "sentido_via", "tipo_acidente", "causa_acidente"]
X = df[X_COLS].astype(str)
y = df["acidente_fatal"]

X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.3, random_state=SEED, stratify=y)
encoder = OneHotEncoder(handle_unknown="ignore", min_frequency=100, sparse_output=False)
Xtr = encoder.fit_transform(X_treino)   # categorias aprendidas só no treino
Xte = encoder.transform(X_teste)

def treinar(class_weight, max_depth):
    return DecisionTreeClassifier(max_depth=max_depth, min_samples_leaf=300, min_samples_split=600,
                                  class_weight=class_weight, random_state=SEED).fit(Xtr, y_treino)


arvore = treinar("balanced", 4)    # árvore principal v3 (4 níveis, 14 folhas)
colunas = encoder.get_feature_names_out()
Xall = encoder.transform(X)        # base inteira codificada, para contar os acidentes de cada folha

# ---------------------------------------------------------------
# 1. Extrair: percorrer a árvore e montar o texto de cada caminho até uma folha
# ---------------------------------------------------------------
def separar(nome):
    # "tipo_acidente_COLISÃO FRONTAL" -> ("tipo_acidente", "COLISÃO FRONTAL")
    for c in sorted(X_COLS, key=len, reverse=True):
        if nome.startswith(c + "_"):
            return c, nome[len(c) + 1:]
    return nome, ""

estrutura = arvore.tree_
def coletar_folhas(no=0, condicoes=()):
    esquerda, direita = estrutura.children_left[no], estrutura.children_right[no]
    if esquerda == -1:                                   # folha: o caminho até aqui é a regra
        yield no, list(condicoes)
        return
    var, cat = separar(colunas[estrutura.feature[no]])
    yield from coletar_folhas(esquerda, condicoes + ((var, "≠", cat),))   # esquerda: NÃO é a categoria
    yield from coletar_folhas(direita, condicoes + ((var, "=", cat),))    # direita: É a categoria

def texto_regra(condicoes):
    # uso_solo só tem SIM e NÃO: "≠ SIM" é o mesmo que "= NÃO" (e vice-versa)
    trocar = {("uso_solo", "SIM"): "NÃO", ("uso_solo", "NÃO"): "SIM"}
    condicoes = [(v, "=", trocar[(v, c)]) if op == "≠" and (v, c) in trocar else (v, op, c)
                 for v, op, c in condicoes]
    iguais = {v for v, op, _ in condicoes if op == "="}
    partes, vistos = [], set()
    for v, op, c in condicoes:
        if op == "=" and (v, c) not in vistos:
            partes.append(f"{v} = {c}"); vistos.add((v, c))
    # "≠" de uma variável que já tem "=" é redundante; vários "≠" da mesma variável viram uma condição
    negacoes = {}
    for v, op, c in condicoes:
        if op == "≠" and v not in iguais:
            negacoes.setdefault(v, []).append(c)
    partes += [f"{v} ≠ {' / '.join(cs)}" for v, cs in negacoes.items()]
    return " E ".join(partes)

# ---------------------------------------------------------------
# 2. Calcular: registros, fatais, cobertura, confiança e lift (base inteira)
# ---------------------------------------------------------------
# Cobertura = registros da regra / total de acidentes
# Confiança = fatais da regra / registros da regra
# Lift      = confiança / taxa global (7,18%); acima de 1 = mais fatais que a média
folha_all = arvore.apply(Xall)      # em que folha cai cada acidente da base inteira
folha_teste = arvore.apply(Xte)     # idem para o teste (checagem de estabilidade)
total, taxa_global = len(y), y.mean()

def metricas(folhas):
    na_regra, no_teste = np.isin(folha_all, folhas), np.isin(folha_teste, folhas)
    registros, fatais = int(na_regra.sum()), int(y[na_regra].sum())
    return {"registros": registros, "fatais": fatais, "cobertura": registros / total,
            "confianca": fatais / registros, "lift": fatais / registros / taxa_global,
            # Lift recalculado só no teste: se ficar perto do Lift da base, a regra é estável
            "lift_teste": y_teste[no_teste].mean() / y_teste.mean()}

regras = pd.DataFrame([{"folha": str(no), "regra": texto_regra(c), **metricas([no])}
                       for no, c in coletar_folhas()])
regras.round(4).to_csv("regras_todas.csv", index=False, sep=";", decimal=",", encoding="utf-8-sig")

# ---------------------------------------------------------------
# 3. Filtrar: cobertura mínima de 1% e lift acima de 1
# ---------------------------------------------------------------
# Regras pequenas podem ter Lift extremo por acaso; regras com Lift <= 1 não indicam risco maior.
regras["passa_filtro"] = (regras["cobertura"] >= COBERTURA_MINIMA) & (regras["lift"] > 1)
print(f"Regras: {len(regras)} | cobertura >= 1%: {(regras['cobertura'] >= COBERTURA_MINIMA).sum()} "
      f"| cobertura >= 1% e lift > 1: {regras['passa_filtro'].sum()}")

# As folhas 25 e 26 (colisão frontal + rural + contramão, de noite e fora da noite) têm Lift alto,
# mas ficam abaixo de 1% cada. Somadas no nó pai, formam uma regra que passa no filtro (regra A).
filhas = ["25", "26"]
condicoes_pai = [c for no, c in coletar_folhas() if str(no) == "25"][0][:-1]   # tira a última pergunta
agregada = {"folha": "25+26", "regra": texto_regra(condicoes_pai),
            **metricas([int(f) for f in filhas]), "passa_filtro": True}

# ---------------------------------------------------------------
# 4. Ordenar: do maior Lift para o menor
# ---------------------------------------------------------------
ranking = (pd.concat([regras[regras["passa_filtro"]], pd.DataFrame([agregada])])
           .sort_values("lift", ascending=False).reset_index(drop=True))
ranking.insert(0, "posicao", [str(i + 1) for i in range(len(ranking))])

# ---------------------------------------------------------------
# 5. Interpretar: tradução para linguagem analítica e cautelas
# ---------------------------------------------------------------
traducao = {
    "25+26": ("Colisão frontal em trecho rural, com causa registrada \"transitar na contramão\".",
              "Quase metade termina em morte (46,6%): o grupo mais letal da árvore.",
              "Nó intermediário (folhas 25 + 26), não uma folha. A causa é registrada após a apuração "
              "e quase repete o tipo de acidente: descreve o evento, não prova o motivo."),
    "11": ("Atropelamento de pedestre em trecho rural, fora do pleno dia (amanhecer, anoitecer ou noite).",
           "46,2% terminam em morte, 6,4 vezes a média. Praticamente empatado com a regra A.",
           "\"Fora do pleno dia\" junta amanhecer, anoitecer e noite. Iluminação e velocidade são "
           "hipóteses: não estão na base. Associação, não causa."),
    "22": ("Colisão frontal em trecho rural, sem contramão registrada, fora das 18h-20h.",
           "3 em cada 10 terminam em morte. É a regra de maior volume entre as de Lift alto (2,4% da base).",
           "A exclusão das 18h-20h tem pouco valor gerencial: a irmã (folha 23, só 18h-20h) também tem "
           "Lift alto (3,3). Na prática, o recado é colisão frontal rural."),
    "12": ("Atropelamento de pedestre em trecho urbano, fora do pleno dia.",
           "28,3% de fatais: bem acima da média, mas abaixo do mesmo caso em trecho rural (46,2%).",
           "A diferença rural x urbano pode refletir velocidade ou distância do socorro: hipóteses. "
           "\"Urbano\" inclui trechos de rodovia federal dentro de cidades."),
    "18": ("Colisão frontal em trecho urbano, sem contramão registrada.",
           "12,6% de fatais: risco moderado (Lift 1,8), bem menor que o da colisão frontal rural.",
           "Lift do teste (1,54) mais baixo que o da base (1,76): regra menos estável. Prioridade inferior."),
    "8":  ("Trecho rural, pista simples, demais tipos de acidente (exceto colisão frontal e atropelamento).",
           "Cobre 27,7% de todos os acidentes, mas a taxa de fatais (7,3%) é a média: Lift 1,01.",
           "Frequência não é risco: muito volume, risco comum. É também a folha que gera a maior parte "
           "dos falsos positivos da Atividade 3."),
}
for i, col in enumerate(["regra_analitica", "interpretacao", "cautelas"]):
    ranking[col] = ranking["folha"].map(lambda f: traducao[f][i])

COLS = ["posicao", "folha", "regra_analitica", "regra", "registros", "fatais", "cobertura",
        "confianca", "lift", "lift_teste", "interpretacao", "cautelas"]
ranking[COLS].round(4).to_csv("regras_ranqueadas.csv", index=False, sep=";", decimal=",",
                              encoding="utf-8-sig")
pd.set_option("display.width", 250, "display.max_colwidth", 70)
print(ranking[["posicao", "folha", "registros", "fatais", "cobertura", "confianca", "lift", "lift_teste"]]
      .round(3).to_string(index=False))
