# Atividade Prática 2: Treinar a Primeira Árvore
# Objetivo: treinar uma árvore de decisão rasa e legível que separe grupos de acidentes
# com proporções diferentes de fatalidade (acidente_fatal = 1).
#
# Entradas: dados_brutos/acidentes2025.csv (PRF, acidentes em rodovias federais, 2025)
# Saídas:   metricas_iniciais.csv, metricas_iniciais.txt, arvore_decisao.png,
#           regras_arvore.txt, importancia_variaveis.csv

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # permite salvar a imagem sem abrir janela
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

CAMINHO = Path(__file__).resolve().parents[2] / "dados_brutos" / "acidentes2025.csv"   # ajuste se o arquivo estiver em outra pasta
SEED = 42                         # mesma semente em tudo: resultados reprodutíveis

# ---------------------------------------------------------------
# 0. Carregar a base, limpar e criar a variável-alvo
# ---------------------------------------------------------------
# decimal="," já converte números como "546,2"; latin-1 preserva os acentos
df = pd.read_csv(CAMINHO, sep=";", encoding="utf-8-sig", decimal=",", low_memory=False)
df = df.drop_duplicates()

# Textos em MAIÚSCULAS e sem espaços, para "Chuva" e "CHUVA" não virarem categorias diferentes.
# Nulos de texto viram "IGNORADO" (categoria explícita, em vez de linha descartada).
for c in df.select_dtypes(exclude=["number", "datetime"]).columns:
    df[c] = df[c].astype("string").str.strip().str.upper().replace({"": pd.NA}).fillna("IGNORADO")

# Variáveis derivadas, conforme a auditoria da Atividade 1
df["mes"] = pd.to_datetime(df["data_inversa"], errors="coerce").dt.month          # data -> mês
hora = pd.to_datetime(df["horario"], format="%H:%M:%S", errors="coerce").dt.hour
df["faixa_horaria"] = hora.apply(lambda h: "IGNORADO" if pd.isna(h)                # hora -> blocos de 3 h
                                 else f"{int(h // 3) * 3:02d}H-{int(h // 3) * 3 + 2:02d}H")
df["br_formatada"] = df["br"].apply(lambda v: "BR-IGNORADA" if pd.isna(v) or v == 0   # rodovia é categoria
                                    else f"BR-{int(v):03d}")
df["tracado_principal"] = df["tracado_via"].str.split(";").str[0]                  # 605 combinações -> 12

# Alvo: 1 quando houve pelo menos uma morte, senão 0
df["acidente_fatal"] = (df["mortos"].fillna(0) >= 1).astype(int)
taxa_global = df["acidente_fatal"].mean()
print(f"Acidentes: {len(df):,} | fatais: {df['acidente_fatal'].sum():,} | taxa global: {taxa_global:.2%}")

# ---------------------------------------------------------------
# 1. Separar X e y e codificar as variáveis categóricas (One-Hot Encoding)
# ---------------------------------------------------------------
# Só entram as 13 variáveis aprovadas na auditoria (Atividade 1): contexto conhecido
# antes do desfecho. Ficam de fora km, latitude, longitude e municipio (específicas demais)
# e veiculos (registrada após o evento).
X_COLS = ["uf", "br_formatada", "mes", "dia_semana", "faixa_horaria", "fase_dia",
          "condicao_metereologica", "tipo_pista", "tracado_principal", "uso_solo",
          "sentido_via", "tipo_acidente", "causa_acidente"]
PROIBIDAS = ["mortos", "feridos", "feridos_leves", "feridos_graves", "ilesos", "ignorados",
             "pessoas", "classificacao_acidente", "acidente_fatal"]
assert not set(PROIBIDAS) & set(X_COLS), "Vazamento: variável derivada do desfecho em X"

X = df[X_COLS].astype(str)   # tudo como categoria (mês também: 12 não é "maior" que 1 em risco)
y = df["acidente_fatal"]

# OneHotEncoder em vez de pd.get_dummies porque:
# - aprende as categorias só no treino (fit) e apenas aplica no teste (transform);
# - min_frequency=100 agrupa categorias raras, evitando regras com meia dúzia de casos;
# - handle_unknown="ignore" não quebra se aparecer categoria nova no teste.
encoder = OneHotEncoder(handle_unknown="ignore", min_frequency=100, sparse_output=False)

# ---------------------------------------------------------------
# 2. Separar treino e teste
# ---------------------------------------------------------------
# 70% treino / 30% teste. stratify=y mantém os mesmos ~7,2% de fatais nos dois conjuntos.
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.3, random_state=SEED, stratify=y
)
Xtr = encoder.fit_transform(X_treino)   # aprende as categorias SÓ no treino
Xte = encoder.transform(X_teste)        # aplica no teste, sem reaprender
colunas = encoder.get_feature_names_out()
print(f"Colunas após One-Hot: {len(colunas)} | treino: {len(X_treino):,} | teste: {len(X_teste):,}")

# ---------------------------------------------------------------
# 3. Treinar a árvore com profundidade controlada (3 ou 4)
# ---------------------------------------------------------------
# max_depth: no máximo 3 ou 4 perguntas por regra, para a árvore continuar legível.
# min_samples_leaf=300: nenhuma folha com menos de 300 acidentes (evita regra de grupo minúsculo).
# min_samples_split=600: só divide nós com pelo menos 600 registros.
# class_weight="balanced": dá mais peso aos fatais; sem isso a árvore responde sempre "não fatal".
def treinar(class_weight, max_depth):
    return DecisionTreeClassifier(max_depth=max_depth, min_samples_leaf=300, min_samples_split=600,
                                  class_weight=class_weight, random_state=SEED).fit(Xtr, y_treino)

# Três versões para justificar as escolhas de peso e profundidade
modelos = {
    "v1 - prof. 4, sem peso": treinar(None, 4),
    "v2 - prof. 3, balanced": treinar("balanced", 3),
    "v3 - prof. 4, balanced": treinar("balanced", 4),
}
arvore = modelos["v3 - prof. 4, balanced"]   # árvore principal: mais detalhe para as regras

# ---------------------------------------------------------------
# 4. Visualizar a árvore e salvar métricas iniciais
# ---------------------------------------------------------------
# Métricas iniciais calculadas no TREINO. A avaliação no teste é a Atividade 3.
linhas = []
for nome, m in modelos.items():
    p = m.predict(Xtr)
    linhas.append({"versão": nome, "folhas": m.get_n_leaves(), "profundidade": m.get_depth(),
                   "acurácia": accuracy_score(y_treino, p),
                   "precisão (fatal)": precision_score(y_treino, p, zero_division=0),
                   "recall (fatal)": recall_score(y_treino, p),
                   "F1 (fatal)": f1_score(y_treino, p)})
metricas = pd.DataFrame(linhas).set_index("versão").round(3)
# ';' e vírgula decimal: abre direto no Excel em português
metricas.to_csv("metricas_iniciais.csv", sep=";", decimal=",", encoding="utf-8-sig")

matriz = confusion_matrix(y_treino, arvore.predict(Xtr))
with open("metricas_iniciais.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Métricas iniciais no TREINO (a avaliação no teste é a Atividade 3)\n\n")
    arquivo.write(metricas.to_string() + "\n\n")
    arquivo.write("Matriz de confusão da v3 no treino (linhas = real, colunas = previsto)\n")
    arquivo.write("             previsto 0   previsto 1\n")
    arquivo.write(f"real 0       {matriz[0][0]:>10}   {matriz[0][1]:>10}\n")
    arquivo.write(f"real 1       {matriz[1][0]:>10}   {matriz[1][1]:>10}\n")

# Nomes legíveis: "tipo_acidente_COLISÃO FRONTAL" -> "tipo_acidente = COLISÃO FRONTAL"
def separar(nome):
    for c in sorted(X_COLS, key=len, reverse=True):
        if nome.startswith(c + "_"):
            return c, nome[len(c) + 1:]
    return nome, ""
nomes = [f"{a} = {b}" for a, b in map(separar, colunas)]

# Desenho da árvore com rótulos legíveis.
# O plot_tree padrão mostra "<= 0.5" e proporções ponderadas pelo class_weight, que não são a taxa real.
# Aqui cada nó mostra a pergunta, quantos acidentes do treino passam por ele e a taxa REAL de fatais.
t = arvore.tree_
caminho = arvore.decision_path(Xtr)                          # quais nós cada acidente do treino percorre
n_no = np.asarray(caminho.sum(axis=0)).ravel()               # acidentes por nó
f_no = np.asarray(caminho.T @ y_treino.values).ravel()       # fatais por nó
taxa_treino = y_treino.mean()

plt.figure(figsize=(28, 11))
anotacoes = plot_tree(arvore, feature_names=nomes, class_names=["não fatal", "fatal"],
                      filled=False, rounded=True, impurity=False, fontsize=9)
no = 0
for a in anotacoes:
    texto = a.get_text().strip()
    if texto in ("True", "False"):                     # setas da raiz
        a.set_text("não" if texto == "True" else "sim")
        continue
    taxa = f_no[no] / n_no[no]
    base = (f"n = {n_no[no]:,}".replace(",", ".") +                   # milhar com ponto, decimal com vírgula
            f"\ntaxa real {taxa:.1%} | Lift {taxa / taxa_treino:.2f}".replace(".", ","))
    if t.children_left[no] == -1:                      # folha
        prev = "fatal" if t.value[no][0].argmax() == 1 else "não fatal"
        a.set_text(f"FOLHA {no}\n{base}\nprevisão: {prev}")
    else:                                              # nó de decisão
        var, cat = separar(colunas[t.feature[no]])
        a.set_text(f"{var} = {cat}?\n{base}")
    no += 1
plt.title("Árvore v3 (4 níveis, balanced) - acidente fatal, PRF 2025 | "
          "esquerda = não é a categoria, direita = é a categoria | taxa real no treino; Lift = taxa / 7,18%",
          fontsize=13)
plt.tight_layout()
plt.savefig("arvore_decisao.png", dpi=150)

# Versão em texto das regras (cada caminho até uma folha é uma regra SE-ENTÃO)
with open("regras_arvore.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(export_text(arvore, feature_names=nomes))

# Importância: soma as colunas 0/1 de volta para a variável original
importancia = (pd.Series(arvore.feature_importances_, index=colunas)
               .groupby(lambda n: separar(n)[0]).sum().sort_values(ascending=False))
importancia = importancia[importancia > 0]
importancia.round(3).to_csv("importancia_variaveis.csv", sep=";", decimal=",", encoding="utf-8-sig",
                            header=["importância"])

print("\nMétricas iniciais (treino):\n", metricas.to_string())
print("\nImportância por variável:\n", (importancia * 100).round(1).astype(str) + "%")
