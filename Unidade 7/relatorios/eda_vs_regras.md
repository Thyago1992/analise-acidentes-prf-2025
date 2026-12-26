# Atividade Prática 5: EDA versus Regras da Árvore
Os achados da EDA foram recalculados na base de 2025 (72.529 acidentes; 7,18% fatais), com taxa de fatais e Lift por categoria, exigindo pelo menos 500 registros. Se os seus achados do Módulo 5 forem outros, troque a primeira coluna do quadro pelos seus. As regras são as da Atividade 4 (árvore v3). 

## 1 e 2. As 5 principais regras por Lift
|**#**|**Regra**|**Registros**|**Cobertura**|**Confiança**|**Lift**|
|---|---|---|---|---|---|
|1|Colisão frontal em trecho rural, com causa registrada "transitar na contramão".|1.117|1,5%|46,6%|6,48|
|2|Atropelamento de pedestre em trecho rural, fora do pleno dia (amanhecer, anoitecer ou noite).|885|1,2%|46,2%|6,43|
|3|Colisão frontal em trecho rural, sem contramão registrada, fora das 18h-20h.|1.722|2,4%|31,1%|4,33|
|4|Atropelamento de pedestre em trecho urbano, fora do pleno dia.|1.133|1,6%|28,3%|3,94|
|5|Colisão frontal em trecho urbano, sem contramão registrada.|871|1,2%|12,6%|1,76|

## 3. Variáveis recorrentes nas 5 regras
tipo_acidente (5 de 5), uso_solo (5), causa_acidente (3), fase_dia (2) e faixa_horaria (1). **Atenção: variável não é categoria.** uso_solo aparece nas 5 regras, mas o trecho rural só nas regras 1, 2 e 3; as regras 4 e 5 são urbanas. Do mesmo modo, causa_acidente entra na regra 1 como “= contramão” e nas regras 3 e 5 como “≠ contramão”. UF, BR, clima, dia da semana e tipo de pista, que se destacam na EDA, não aparecem em nenhuma das 5. 

## 4. Quadro comparativo: EDA × árvore
|**Achado da EDA**|**Regra da árvore relacionada**|**Interpretação conjunta**|**Cautela metodológica**|
|---|---|---|---|
|**Tipo de acidente.**Atropelamento de pedestre:<br>29,5% (Lift 4,11); colisão frontal: 29,5% (Lift<br>4,10). Os demais tipos ficam abaixo de 10%.|As duas primeiras divisões da árvore<br>são colisão frontal e atropelamento;<br>as 5 regras nascem desses dois tipos.|**Convergência total.**A árvore escolheu sozinha os<br>dois tipos que a EDA já destacava.|Associação. O tipo descreve a violência do<br>choque; não diz o que levou ao acidente.|
|**Trecho rural × urbano.**Rural: 9,1% (Lift 1,27);<br>urbano: 4,6% (Lift 0,64). Na colisão frontal:<br>35,1% × 15,7%. No atropelamento: 40,0% ×<br>22,4%.|Regras 1, 2 e 3 são rurais (Lift 6,48,<br>6,43 e 4,33); as 4 e 5 são urbanas<br>(Lift 3,94 e 1,76).|**Convergência.**Para o mesmo tipo de acidente, a<br>versão rural tem sempre Lift maior.|Hipótese: velocidade maior e socorro mais<br>distante, que não estão na base. Rural sozinho<br>não basta: rural + pista simples + demais tipos<br>tem Lift 1,01 (folha 8).|
|**Fase do dia.**Amanhecer: 11,2% (Lift 1,56);<br>plena noite: 10,2% (Lift 1,42); pleno dia: 5,1%<br>(Lift 0,71).|Só nas regras de atropelamento (2 e<br>4: fora do pleno dia).|**Convergência parcial.**No atropelamento, a noite<br>(37,2%) supera o pleno dia (16,6%). Na colisão<br>frontal quase não há diferença (29,6% × 28,8%), o<br>que explica a árvore não usar a fase do dia ali.|“Fora do pleno dia” junta amanhecer, anoitecer e<br>noite, com taxas diferentes (no atropelamento, o<br>anoitecer tem 18,9%). Iluminação é hipótese.|
|**Causa do acidente.**Pedestre andava na pista:<br>41,3% (Lift 5,74); entrada inopinada do<br>pedestre: 30,4% (Lift 4,24); contramão: 29,7%<br>(Lift 4,14); ultrapassagem indevida: 17,1% (Lift<br>2,38).|Só “transitar na contramão” aparece<br>(regra 1 com contramão; 3 e 5 sem).<br>Na colisão frontal, contramão tem<br>38,5% de fatais contra 24,7% sem.|**Divergência parcial.**As causas de pedestre<br>somem porque “atropelamento” já diz quase o<br>mesmo. A ultrapassagem indevida não entra: a<br>árvore rasa usa poucas perguntas.|A causa é registrada após a apuração. Quando<br>duas variáveis dizem quase o mesmo, a árvore<br>usa uma e esconde a outra: não usar a árvore<br>como ranking de causas.|
|**Tipo de pista.**Simples: 9,9% (Lift 1,37); dupla:<br>4,9% (Lift 0,68); múltipla: 4,1% (Lift 0,57).|Não entra nas 5 regras. Aparece na<br>folha 8 (rural + pista simples, Lift<br>1,01) e nos atropelamentos de dia<br>(folhas 14 e 15).|**Divergência parcial.**Na colisão frontal a pista<br>simples pesa (31,3% × 13,7% na dupla), mas no<br>atropelamento a relação se inverte (dupla 31,6% ×<br>simples 27,4%).|O efeito depende do tipo de acidente; parte dele<br>pode estar absorvida pelo trecho rural (hipótese).<br>Não generalizar a taxa isolada da EDA.|
|**Horário.**03h-05h: 12,9% (Lift 1,80); 00h-02h:<br>11,1% (Lift 1,54).|Só na regra 3, como exclusão de<br>18h-20h.|**Divergência.**A madrugada não aparece: a fase do<br>dia já carrega parte dessa informação.|A exclusão das 18h-20h tem pouco valor<br>gerencial; não ler como “horário seguro”.|
|**Local, clima e dia.**MA: 18,7% (Lift 2,60);<br>BR-222: 18,2% (Lift 2,54); neblina: 10,8% (Lift<br>1,51); domingo: 8,9% (Lift 1,23).|Nenhuma. UF, BR, clima e dia da<br>semana não entram nas regras.|**Divergência.**O padrão aparece só na EDA.|Hipótese a investigar. A árvore tem 4 níveis: não<br>entrar nela não prova ausência de associação.<br>Parte do efeito de UF/BR pode refletir a mistura de<br>tipos de acidente e de trechos rurais.|
|**Número de veículos.**1 veículo: 3,6%; 2: 7,3%;<br>3: 11,4%; 4 ou mais: 15,9% de fatais.|Nenhuma: a variável foi excluída na<br>auditoria (Atividade 1).|**Sem comparação.**A EDA mostra gradiente forte,<br>mas a variável ficou fora do modelo.|É registrada depois do acidente; decisão<br>conservadora para não usar informação posterior<br>ao evento.|

## 5. Síntese interpretativa
EDA e árvore contam a mesma história: os acidentes fatais se concentram em colisões frontais e atropelamentos de pedestre, ainda mais em trecho rural e, no caso dos pedestres, fora do pleno dia. A árvore acrescenta o que a EDA, olhando uma variável por vez, não mostra: as **combinações** . Colisão frontal rural com contramão registrada chega a 46,6% de fatais (Lift 6,48); atropelamento rural fora do pleno dia, a 46,2% (Lift 6,43), contra 29,5% de cada tipo isolado. A EDA, por sua vez, mostra o que a árvore rasa deixa de fora: estados e rodovias com taxa alta (MA, BR-222), neblina e domingo, que merecem investigação adicional. Quando duas variáveis dizem quase o mesmo (atropelamento e causas de pedestre), a árvore mostra só uma. A árvore deve ser lida como um resumo de combinações de risco, e a EDA como o retrato de cada fator isolado: uma não substitui a outra. 

|**Nível**|**O que é**|**Nesta análise**|
|---|---|---|
|**Associação**|O que os dados mostram.|Todas as taxas e regras acima: onde os fatais se concentram nos dados de 2025.|
|**Hipótese**|Explicação plausível, ainda não testada.|Velocidade, iluminação, tráfego pesado e tempo de socorro explicariam as diferenças; nenhuma está na base.|
|**Causalidade**|Não pode ser afirmada.|Seria preciso comparar situações iguais que só diferissem no fator. Evitar “X causa mortes”.|
