# M9 · AP2: Auditoria das bases (PRF 2025)
Thyago Antonio Sampaio Valadares · 25/12/2026 

## Resultado
As duas bases estão **aprovadas quanto ao alvo, à leitura de km, ao vazamento e à unicidade do id** . 

A evidência vem do código e das saídas salvas em Unidade 4/modulo4_preparacao_dados.ipynb e da reabertura dos arquivos CSV na conferência final. 

## Quadro de verificação das bases
|**Verificação**|**Base analítica**|**Base modelável**|**Situação**|
|---|---|---|---|
|Finalidade|EDA, dashboard e<br>relatório|Árvore de decisão|Não se<br>aplica|
|Linhas|72.529|72.529|Aprovado|
|Colunas|44 (30 originais + 14<br>criadas)|19 (18 explicativas +<br>alvo)|Aprovado|
|Duplicidades exatas na base bruta|0|Gerada da mesma<br>tabela|Aprovado|
|id repetido|0|Sem a coluna id|Aprovado|
|Alvo: fatais / não fatais|5.210 / 67.319|Cópia da mesma<br>coluna|Aprovado|
|Taxa global|7,18%|7,18%|Aprovado|
|Violações da regra do alvo|0|Cópia da mesma<br>coluna|Aprovado|
|mortos, feridos, total_vitimas,<br>indice_gravidade|Presentes (necessárias)|Ausentes|Aprovado|
|feridos_leves, feridos_graves,<br>classificacao_acidente, acidente_grave|Presentes|Ausentes|Aprovado|
|ilesos, ignorados, pessoas|Presentes|Ausentes|Aprovado|
|Nulos em km após a conversão|0|Não se aplica|Aprovado|

## Observações
- **Vazamento:** nenhuma das 11 variáveis de desfecho está na base modelável. O teste automático do notebook cobre só 8; convém incluir ilesos, ignorados e pessoas. 

- **18 explicativas:** é a quantidade esperada para a base do Módulo 4. A versão com 13 vem do Módulo 7, que remove redundâncias. 

- **Redundâncias:** mes e trimestre; dia_semana, dia_semana_num e fim_de_semana; hora, faixa_horaria e turno repetem informação. Não é vazamento, mas vale simplificar antes da árvore. 

- **Coordenadas:** latitude e longitude continuam como texto com vírgula decimal na base analítica. Converta antes de usar em mapas. 

## Texto para o README
### Auditoria das bases (Módulo 9)
- A base analítica (72.529 linhas, 44 colunas) mantém as variáveis de desfecho, necessárias aos indicadores. 

- A base modelável (72.529 linhas, 18 explicativas e o alvo) não contém mortos, feridos, feridos_leves, feridos_graves, total_vitimas, indice_gravidade, acidente_grave, classificacao_acidente, ilesos, ignorados nem pessoas, para evitar vazamento de dados. 

- O alvo acidente_fatal vale 1 quando mortos >= 1: 5.210 fatais e 67.319 não fatais (7,18%), sem violações. 

- causa_acidente foi mantida com cautela, pois é registrada após a apuração do acidente. 

- Os CSVs tratados usam ; como separador e ponto decimal em km. 

## Conferência final
Os CSVs foram reabertos e testados (linhas, id único, regra do alvo, colunas proibidas e km). O script Unidade 9/validar_entrega.py terminou com 0 falhas.
