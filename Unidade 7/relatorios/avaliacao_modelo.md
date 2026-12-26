# Avaliação do modelo
Árvore de decisão v3 (4 níveis, class_weight='balanced') para prever acidente fatal, avaliada nos 21.759 acidentes do conjunto de teste (30% da base, 1.563 fatais), que não foram usados no treino. 

## 1 e 2. Previsões no teste e matriz de confusão
![Matriz de confusão da árvore v3 no teste](matriz_confusao.png)

VP = 1.120: fatais previstos como fatais FN = 443: fatais que o modelo deixou passar FP = 7.256: não fatais marcados como fatais (alarme falso) VN = 12.940: não fatais previstos como não fatais Precisão (fatal) = 1.120 ÷ (1.120 + 7.256) = 13,4% Recall (fatal) = 1.120 ÷ (1.120 + 443) = 71,7% Acurácia = (1.120 + 12.940) ÷ 21.759 = 64,6% 

## 3 e 4. Relatório de classificação: classes 0 e 1
|**Classe**|**Precisão**|**Recall**|**F1**|**Casos**|
|---|---|---|---|---|
|Não fatal (0)|96,7%|64,1%|0,771|20.196|
|Fatal (1)|13,4%|71,7%|0,225|1.563|
|Acurácia geral|64,6%|||21.759|

Comparação com as outras versões da Atividade 2 (mesmo teste): 

|**Versão**|**Acurácia**|**Precisão**<br>**(1)**|**Recall (1)**|**F1 (1)**|**VP / FP / FN / VN**|
|---|---|---|---|---|---|
|v1 — prof. 4, sem peso|92,8%|0,0%|0,0%|0,000|0 / 0 / 1.563 / 20.196|
|v2 — prof. 3, balanced|88,4%|29,2%|43,3%|0,349|677 / 1.643 / 886 / 18.553|
|v3 — prof. 4, balanced|64,6%|13,4%|71,7%|0,225|1.120 / 7.256 / 443 / 12.940|

## 5. Interpretação
O modelo identifica bem acidentes fatais? Em parte. Ele encontra 1.120 dos 1.563 fatais do teste (recall de 71,7%, cerca de 7 em cada 10), mas 443 passam sem ser percebidos. 

Ele erra muito? Em qual direção? Sim, e sobretudo em falsos positivos: 7.256 não fatais foram marcados como fatais. Por isso a precisão da classe fatal é de apenas 13,4%: de cada 7 a 8 alertas de “fatal”, só 1 está certo. Na classe 0 ocorre o oposto: quando diz “não fatal”, o modelo acerta 96,7%, mas reconhece só 64,1% dos não fatais. A causa está no class_weight='balanced': toda folha com taxa de fatais acima da média (7,2%) vira “fatal”. Uma única folha (trecho rural + pista simples + demais tipos de acidente), com taxa praticamente igual à média, gera 5.613 dos 7.256 alarmes falsos (77%). A v2 (3 níveis) é mais equilibrada: F1 de 0,349, com precisão de 29,2% e recall de 43,3%. 

A métrica é suficiente para confiar nas regras? Não. A acurácia engana em base desbalanceada: a v1, sem peso, tem 92,8%, exatamente a acurácia de quem chuta sempre “não fatal”, e recall de 0%. A v3 tem acurácia menor (64,6%) e é mais útil para achar fatais. Mesmo assim, o F1 da classe fatal (0,225) é modesto: a árvore serve para descrever grupos de maior risco, não para prever acidente a acidente. O F1 no treino (0,228) e no teste (0,225) é quase igual, então não houve sobreajuste. Para confiar numa regra, é preciso olhar Cobertura e Lift de cada folha (Atividade 4) e comparar com a análise exploratória (Atividade 5). 

O que ainda precisa ser verificado? (1) Validação cruzada, para não depender de uma única divisão treino/teste. (2) Ajuste do limiar de decisão (ou da profundidade), conforme o custo relativo de alarmes falsos e fatais perdidos. (3) Estabilidade com dados de outros anos, já que a base é só de 2025. (4) causa_acidente é registrada após a apuração: confirmar que nenhuma categoria antecipa o desfecho. (5) Variáveis ausentes da base, como velocidade, fiscalização, fluxo de veículos e iluminação, que podem explicar parte das associações.
