# Atividade 3: Regras em Linguagem Gerencial
Thyago Antonio Sampaio Valadares | Curso Análise de Dados (Aponti) | Base: acidentes PRF 2025 

As regras foram ordenadas por Lift. Para entrar, o grupo precisava ter Cobertura de pelo menos 1% dos acidentes. A média geral de acidentes fatais é 7,18%. 

## Regra 1: colisão frontal em trecho rural com contramão
**Se** o acidente é uma colisão frontal em trecho rural e a causa registrada é transitar na contramão, **então** quase metade dos casos registrados tem morte. 

**Cobertura (tamanho do grupo):** 1.117 acidentes, ou 1,54% da base. Passa no mínimo de 1%. 

**Confiança (mortes dentro do grupo):** 520 dos 1.117 foram fatais (46,6%). 

**Lift (comparação com a média):** a proporção de acidentes fatais é 6,48 vezes a geral. Na árvore, este grupo é a soma de duas folhas vizinhas. 

**Parágrafo para o relatório:** Em 2025, houve 1.117 colisões frontais em trechos rurais com a contramão registrada como causa. Em 520 delas (47%) houve morte, uma proporção mais de seis vezes maior que a do total de acidentes (7%). O resultado mostra associação e não prova a causa, pois a causa é registrada após a apuração e a base não informa velocidade nem condições de ultrapassagem. Recomenda-se avaliar, nesses trechos, a separação das pistas, a sinalização de ultrapassagem e a fiscalização. 

## Regra 2: atropelamento de pedestre em trecho rural
**Se** o acidente é um atropelamento de pedestre, fora do pleno dia e em trecho rural, **então** quase metade dos casos registrados tem morte. 

**Cobertura (tamanho do grupo):** 885 acidentes, ou 1,22% da base. Passa no mínimo de 1%. 

**Confiança (mortes dentro do grupo):** 409 dos 885 foram fatais (46,2%). 

**Lift (comparação com a média):** a proporção de acidentes fatais é 6,43 vezes a geral. 

**Parágrafo para o relatório:** Em 2025, houve 885 atropelamentos de pedestres em trechos rurais fora do pleno dia (amanhecer, anoitecer ou noite). Em 409 deles (46%) houve morte, uma proporção mais de seis vezes maior que a do total de acidentes (7%). O resultado mostra associação, não causa, pois a base não informa iluminação, velocidade ou locais de travessia. Recomenda-se levantar os trechos onde esses casos se repetem e avaliar travessia, iluminação e fiscalização de velocidade.
