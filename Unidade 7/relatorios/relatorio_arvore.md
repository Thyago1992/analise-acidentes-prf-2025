# Atividade Prática 2: Treinar a Primeira Árvore
Base: PRF, acidentes em rodovias federais, 2025 (72.529 acidentes; 5.210 fatais; taxa global de 7,18%). Alvo: acidente_fatal (1 = ao menos uma morte). 

## 1. Separar X e y e codificar (One-Hot)
X usa as 13 variáveis aprovadas na auditoria da Atividade 1: uf, br_formatada, mes, dia_semana, faixa_horaria, fase_dia, condicao_metereologica, tipo_pista, tracado_principal, uso_solo, sentido_via, tipo_acidente e causa_acidente. Nenhuma contagem de vítimas nem classificacao_acidente entra em X (verificado com assert). O OneHotEncoder aprende as categorias só no treino e agrupa as que têm menos de 100 registros (min_frequency=100): resultado de 204 colunas 0/1. 

## 2. Separar treino e teste
70% treino (50.770 acidentes) e 30% teste (21.759), com stratify=y para manter os ~7,2% de fatais nos dois conjuntos e random_state=42 para reprodutibilidade. O teste fica reservado para a Atividade 3. 

## 3. Treinar com profundidade controlada
Parâmetros comuns: min_samples_leaf=300 (nenhuma folha com menos de 300 acidentes) e min_samples_split=600. Foram treinadas três versões para justificar as escolhas: 

|**Versão**|**Folhas**|**Níveis**|**Acurácia**|**Precisão (fatal)**|**Recall (fatal)**|**F1 (fatal)**|
|---|---|---|---|---|---|---|
|v1 — prof. 4, sem peso|14|4|92,8%|0,0%|0,0%|0,000|
|v2 — prof. 3, balanced|8|3|88,4%|29,6%|44,4%|0,355|
|v3 — prof. 4, balanced|14|4|64,8%|13,5%|72,3%|0,228|

Métricas iniciais calculadas no treino; a avaliação no teste é a Atividade 3. 

## Como ler
- v1 (sem peso): acurácia de 92,8%, mas recall 0%: a árvore responde sempre “não fatal”. É exatamente a acurácia de quem chuta a classe majoritária. Por isso o class_weight='balanced' é necessário. 

- v2 × v3: a v2 tem F1 maior (0,355), mas a v3 foi escolhida como árvore principal porque o objetivo é explicar padrões, não só prever: com 4 níveis ela gera 14 grupos e regras com até 4 condições, o insumo das regras da Atividade 4. O custo é a precisão baixa (13,5%): a v3 marca como “fatal” uma folha grande com taxa praticamente igual à média (folha 8). 

## Importância das variáveis (soma das colunas 0/1 de cada variável)
|**Variável**|**Importância**|
|---|---|
|tipo_acidente|81,4%|
|uso_solo|9,4%|
|tipo_pista|5,9%|
|fase_dia|2,7%|
|causa_acidente|0,4%|
|faixa_horaria|0,1%|

O tipo de acidente faz quase toda a separação; uso do solo, tipo de pista e fase do dia refinam os grupos. Importância indica uso pela árvore, não causa. 

## 4. Visualização da árvore v3
![Árvore de decisão v3](arvore_v3.png)

Esquerda = o acidente não é da categoria perguntada; direita = é. Cada caixa mostra quantos acidentes do treino passam pelo nó (n), a taxa real de fatais e o Lift (taxa ÷ 7,18%). A previsão vem dos pesos balanceados: folhas com taxa acima da média viram “fatal”. 

## Folhas da árvore como regras (treino)
|**Folha**|**Condições (caminho da raiz até a folha)**|**n**|**Taxa**<br>**real**|**Lift**|**Previsão**|
|---|---|---|---|---|---|
|26|tipo_acidente = COLISÃO FRONTAL E uso_solo = NÃO E<br>causa_acidente = TRANSITAR NA CONTRAMÃO E fase_dia<br>= PLENA NOITE|371|49,3%|6,87|fatal|
|11|tipo_acidente = ATROPELAMENTO DE PEDESTRE E<br>fase_dia ≠ PLENO DIA E uso_solo ≠ SIM|626|46,3%|6,45|fatal|
|25|tipo_acidente = COLISÃO FRONTAL E uso_solo = NÃO E<br>causa_acidente = TRANSITAR NA CONTRAMÃO E fase_dia<br>≠ PLENA NOITE|408|44,4%|6,18|fatal|
|22|tipo_acidente = COLISÃO FRONTAL E uso_solo = NÃO E<br>causa_acidente ≠ TRANSITAR NA CONTRAMÃO E<br>faixa_horaria ≠ 18H-20H|1.220|31,7%|4,42|fatal|
|12|tipo_acidente = ATROPELAMENTO DE PEDESTRE E<br>uso_solo = SIM E fase_dia ≠ PLENO DIA|770|28,1%|3,91|fatal|
|23|tipo_acidente = COLISÃO FRONTAL E uso_solo = NÃO E<br>faixa_horaria = 18H-20H E causa_acidente ≠ TRANSITAR<br>NA CONTRAMÃO|373|24,4%|3,40|fatal|
|19|tipo_acidente = COLISÃO FRONTAL E causa_acidente =<br>TRANSITAR NA CONTRAMÃO E uso_solo ≠ NÃO|362|19,6%|2,73|fatal|
|15|tipo_acidente = ATROPELAMENTO DE PEDESTRE E<br>fase_dia = PLENO DIA E tipo_pista = DUPLA|375|17,1%|2,38|fatal|
|14|tipo_acidente = ATROPELAMENTO DE PEDESTRE E<br>fase_dia = PLENO DIA E tipo_pista ≠ DUPLA|381|15,5%|2,16|fatal|
|18|tipo_acidente = COLISÃO FRONTAL E uso_solo ≠ NÃO E<br>causa_acidente ≠ TRANSITAR NA CONTRAMÃO|590|13,4%|1,86|fatal|
|8|uso_solo = NÃO E tipo_pista = SIMPLES E tipo_acidente ≠<br>COLISÃO FRONTAL E tipo_acidente ≠ ATROPELAMENTO<br>DE PEDESTRE|14.036|7,2%|1,01|fatal|
|5|fase_dia = PLENA NOITE E tipo_acidente ≠ COLISÃO<br>FRONTAL E tipo_acidente ≠ ATROPELAMENTO DE<br>PEDESTRE E uso_solo ≠ NÃO|6.128|4,2%|0,58|não fatal|
|7|uso_solo = NÃO E tipo_acidente ≠ COLISÃO FRONTAL E<br>tipo_acidente ≠ ATROPELAMENTO DE PEDESTRE E<br>tipo_pista ≠ SIMPLES|11.686|3,7%|0,52|não fatal|
|4|tipo_acidente ≠ COLISÃO FRONTAL E tipo_acidente ≠<br>ATROPELAMENTO DE PEDESTRE E uso_solo ≠ NÃO E<br>fase_dia ≠ PLENA NOITE|13.444|2,4%|0,33|não fatal|

Critério de qualidade atendido: a árvore tem 4 níveis e 14 folhas, todas com pelo menos 300 acidentes, e usa só variáveis de contexto conhecidas antes do desfecho, sem vazamento. As relações são associações, não causas.
