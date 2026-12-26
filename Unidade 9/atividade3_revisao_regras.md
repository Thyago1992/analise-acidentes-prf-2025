# M9 · AP3: Revisão das regras explicáveis 

Thyago Antonio Sampaio Valadares · 25/12/2026 

## Resultado 

Foram priorizadas **4 regras** entre as 14 da árvore. Juntas, reúnem **7,4% dos acidentes e 36,7% dos acidentes fatais** , sem sobreposição. A taxa global conferida é 5.210 ÷ 72.529 = **7,18%** . 

**Critérios:** Cobertura de pelo menos 1% (cerca de 725 acidentes), Lift de pelo menos 3, Lift estável no teste e condição compreensível para um gestor. 

## Regras priorizadas 

|Regra|SE (proporção fatal alta)|Registros|Fatais|
|---|---|---|---|
|R1|Colisão frontal, trecho rural, causa “transitar na<br>contramão” (folhas 25 + 26)|1.117|520|
|R2|Atropelamento de pedestre, trecho rural, fora do pleno<br>dia (folha 11)|885|409|
|R3|Colisão frontal, trecho rural, sem contramão registrada<br>(folhas 22 + 23)|2.242|660|
|R4|Atropelamento de pedestre, trecho urbano, fora do pleno<br>dia (folha 12)|1.133|321|
|**Conjunto**|**R1 a R4**|**5.377**|**1.910**|

|Regra|Cobertura|Confiança (IC 95%)|Lift|Lift no teste|
|---|---|---|---|---|
|R1|1,54%|46,6% (43,6 a 49,5)|6,48|6,43|
|R2|1,22%|46,2% (43,0 a 49,5)|6,43|6,40|
|R3|3,09%|29,4% (27,6 a 31,4)|4,10|3,90|
|R4|1,56%|28,3% (25,8 a 31,0)|3,94|4,03|
|**Conjunto**|**7,41%**|**35,5%**|**4,95**|**4,86**|

As faixas de R1 e R2 quase coincidem, portanto as duas devem ser tratadas como empatadas. 

## Interpretação gerencial 

- **R1:** em colisões frontais rurais com contramão, cerca de 47 em cada 100 acidentes têm morte, contra 7 no geral. Avaliar separação de fluxos, sinalização de ultrapassagem e fiscalização. A causa é registrada após a apuração. 

- **R2:** em atropelamentos rurais fora do pleno dia, 46 em cada 100 têm morte. Avaliar travessias, iluminação e velocidade perto de povoados. A base não informa iluminação artificial nem velocidade. 

- **R3:** mesmo sem contramão registrada, 29 em cada 100 colisões frontais rurais têm morte. É a regra com mais acidentes fatais (660). As demais causas reúnem situações diferentes. 

- **R4:** em atropelamentos urbanos fora do pleno dia, 28 em cada 100 têm morte. Avaliar passarelas, iluminação e acessos urbanos. “Urbano” é a classificação do trecho na ocorrência. 

**Associação não é causalidade.** As regras descrevem onde os acidentes fatais se concentram nos registros de 2025. Elas não provam que uma condição causa mortes, não medem a chance de um acidente ocorrer e não garantem o efeito de uma intervenção. 

## Revisão das 14 regras 

Regra frágil é a que tem Cobertura abaixo de 1%. “Demais tipos” exclui colisão frontal e atropelamento de pedestre. 

|Regra original|Registros|Lift|Decisão|
|---|---|---|---|
|1. Frontal, rural, contramão, plena noite|535|6,77|Frágil: reunir com a 3 (R1)|
|2. Atropelamento, rural, fora do pleno dia|885|6,43|Priorizar (R2)|
|3. Frontal, rural, contramão, fora da plena<br>noite|582|6,22|Frágil: reunir com a 1 (R1)|
|4. Frontal, rural, sem contramão, fora das 18h<br>às 20h|1.722|4,33|Reunir com a 6 (R3)|
|5. Atropelamento, urbano, fora do pleno dia|1.133|3,94|Priorizar (R4)|
|6. Frontal, rural, sem contramão, 18h às 20h|520|3,32|Frágil: reunir com a 4 (R3)|
|7. Frontal, urbano, contramão|509|2,90|Frágil: acompanhar|
|8. Atropelamento, pleno dia, pista dupla|510|2,43|Frágil: acompanhar|
|9. Atropelamento, pleno dia, outras pistas|529|2,18|Frágil: acompanhar|
|10. Frontal, urbano, sem contramão|871|1,76|Não priorizar: Lift abaixo<br>de 3|
|11. Rural, pista simples, demais tipos|20.092|1,01|Descartar: igual à média|
|12. Urbano, plena noite, demais tipos|8.704|0,56|Descartar: abaixo da<br>média|
|13. Rural, pista dupla ou múltipla, demais<br>tipos|16.757|0,53|Descartar: abaixo da<br>média|
|14. Urbano, fora da plena noite, demais tipos|19.180|0,34|Descartar: abaixo da<br>média|

A união das regras 1 com 3 e 4 com 6 é válida porque são folhas vizinhas, do mesmo ramo da árvore. A regra 11 mostra que volume não é risco: tem muitos acidentes fatais apenas por ser muito grande. 

## Origem dos números 

R1, R2, R4 e a folha 22 foram conferidas em Unidade 

7/resultados/regras_ranqueadas.csv . A R3 soma as folhas 22 e 23. Os números das folhas que não constam nesse arquivo, o Lift no teste da R3 e do conjunto e os intervalos de confiança vêm do gabarito do módulo. Os scripts não foram executados novamente nesta revisão.
