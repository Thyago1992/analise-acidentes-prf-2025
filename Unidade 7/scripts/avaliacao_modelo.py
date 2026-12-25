# Atividade Prática 3: Avaliar o Modelo
# Refaz o preparo da Atividade 2 (mesma base, mesmo X, mesma divisão treino/teste e mesmas árvores)
# e avalia o resultado no conjunto de TESTE, que a árvore nunca viu.
#
# Entradas: dados_brutos/acidentes2025.csv
# Saídas:   matriz_confusao.png, relatorio_classificacao.csv, comparacao_versoes.csv

from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             classification_report, confusion_matrix, ConfusionMatrixDisplay)

CAMINHO = Path(__file__).resolve().parents[2] / "dados_brutos" / "acidentes2025.csv"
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

modelos = {"v1 - prof. 4, sem peso": treinar(None, 4),
           "v2 - prof. 3, balanced": treinar("balanced", 3),
           "v3 - prof. 4, balanced": treinar("balanced", 4)}
arvore = modelos["v3 - prof. 4, balanced"]   # árvore principal da Atividade 2

# ---------------------------------------------------------------
# 1. Gerar previsões no conjunto de teste
# ---------------------------------------------------------------
# Nunca avaliar no treino: a árvore já viu esses dados e o resultado sairia otimista.
previsoes = arvore.predict(Xte)

# ---------------------------------------------------------------
# 2. Calcular a matriz de confusão
# ---------------------------------------------------------------
# VN = não fatal previsto como não fatal | FP = não fatal previsto como fatal (alarme falso)
# FN = fatal previsto como não fatal (fatal perdido) | VP = fatal previsto como fatal
matriz = confusion_matrix(y_teste, previsoes)
vn, fp, fn, vp = matriz.ravel()
print(f"VP = {vp:,} | FP = {fp:,} | FN = {fn:,} | VN = {vn:,}")

fig, ax = plt.subplots(figsize=(5.6, 4.8))
ConfusionMatrixDisplay(matriz, display_labels=["não fatal", "fatal"]).plot(
    ax=ax, cmap="Greys", values_format=",", colorbar=False)
for t in ax.texts:                                   # milhar com ponto (padrão brasileiro)
    t.set_text(t.get_text().replace(",", ".")); t.set_fontsize(15)
ax.set_xlabel("Previsto"); ax.set_ylabel("Real")
ax.set_title("Matriz de confusão - árvore v3 (teste, 21.759 acidentes)", fontsize=10)
plt.tight_layout()
plt.savefig("matriz_confusao.png", dpi=150)

# ---------------------------------------------------------------
# 3. Acurácia, precisão, recall e F1
# ---------------------------------------------------------------
# Acurácia = (VP + VN) / total
# Precisão = VP / (VP + FP): dos alertas de "fatal", quantos estavam certos?
# Recall   = VP / (VP + FN): dos fatais reais, quantos o modelo encontrou?
# F1       = 2 * precisão * recall / (precisão + recall)
print(f"Precisão (fatal) = {vp} / ({vp} + {fp}) = {vp / (vp + fp):.1%}")
print(f"Recall (fatal)   = {vp} / ({vp} + {fn}) = {vp / (vp + fn):.1%}")

# ---------------------------------------------------------------
# 4. Comparar os resultados das classes 0 e 1
# ---------------------------------------------------------------
nomes = ["não fatal (0)", "fatal (1)"]
print(classification_report(y_teste, previsoes, target_names=nomes, digits=3))
relatorio = pd.DataFrame(classification_report(y_teste, previsoes, target_names=nomes,
                                               output_dict=True)).T.round(3)
relatorio.to_csv("relatorio_classificacao.csv", sep=";", decimal=",", encoding="utf-8-sig")

# Armadilha da acurácia: um "modelo" que sempre diz "não fatal"
print(f"Acurácia da v3: {accuracy_score(y_teste, previsoes):.1%} | "
      f"acurácia de quem sempre diz 'não fatal': {1 - y_teste.mean():.1%}")

# As três versões no teste: mostra a troca entre recall e precisão
linhas = []
for nome, m in modelos.items():
    p = m.predict(Xte)
    a, b, c, d = confusion_matrix(y_teste, p).ravel()
    linhas.append({"versão": nome, "acurácia": accuracy_score(y_teste, p),
                   "precisão (1)": precision_score(y_teste, p, zero_division=0),
                   "recall (1)": recall_score(y_teste, p), "F1 (1)": f1_score(y_teste, p),
                   "VP": d, "FP": b, "FN": c, "VN": a})
comparacao = pd.DataFrame(linhas).set_index("versão").round(3)
comparacao.to_csv("comparacao_versoes.csv", sep=";", decimal=",", encoding="utf-8-sig")
print(comparacao.to_string())

# Treino x teste: valores próximos indicam que a árvore não decorou o treino
print(f"F1 (fatal) da v3 - treino: {f1_score(y_treino, arvore.predict(Xtr)):.3f} | "
      f"teste: {f1_score(y_teste, previsoes):.3f}")

# ---------------------------------------------------------------
# 5. Interpretação: ver o PDF "avaliacao_modelo.pdf"
# ---------------------------------------------------------------
