# Storytelling do projeto
Análise de Acidentes da PRF 2025 

Thyago Antonio Sampaio Valadares 

## 1 em cada 14 acidentes tem morte
Em 2025, a Polícia Rodoviária Federal registrou 72.529 acidentes nas rodovias federais. Em 5.210 deles houve pelo menos uma morte, num total de 6.043 mortos e 89.593 vítimas. Isso quer dizer que 7,18% dos acidentes foram fatais: mais ou menos 1 em cada 14. A pergunta que guiou o projeto inteiro foi simples de fazer e difícil de responder: o que está associado a esses casos? Não basta saber onde há mais acidentes. É preciso separar frequência de gravidade, porque o acidente mais comum não é o mais letal. 

## De onde vieram os dados
A fonte é a base aberta da PRF, o DATATRAN 2025. Cada linha é um acidente, com informações como rodovia, município, estado, mês, causa registrada, tipo de acidente, fase do dia, condição do tempo e tipo de pista. A partir dela foi criada a variável acidente_fatal, que vale 1 quando há pelo menos um morto e 0 quando não há. São 5.210 casos com valor 1 e 67.319 com valor 0. Toda comparação do projeto usa os 7,18% como régua: um grupo só chama atenção quando a proporção de fatais nele fica bem acima dessa taxa geral. 

## O caminho, unidade por unidade
O projeto seguiu a lógica do CRISP-DM, em nove unidades. Primeiro veio a compreensão do problema: definir a pergunta, o público e o que contaria como resposta. Depois, a exploração inicial em Excel, com tabelas dinâmicas e os primeiros gráficos. Na terceira unidade, consultas SQL responderam às perguntas de volume e de proporção, com os resultados exportados em arquivos separados. Na quarta, em Python, a base bruta foi tratada e virou duas bases: uma analítica, completa, para explorar e alimentar o painel, e uma modelável, sem as variáveis que já revelam o desfecho, como número de mortos e de feridos. Usar essas variáveis seria vazamento de informação: é como tentar prever o resultado olhando o placar final. 

## O que a exploração mostrou
Com as bases prontas, a quinta unidade mediu os indicadores e a sexta transformou os resultados em um dashboard no Power BI. Apareceu aí a primeira grande lição do projeto: frequência não é risco. Minas Gerais concentra o maior número de acidentes, 9.570, mas 647 foram fatais, ou 6,76%, abaixo da taxa geral. Já o Maranhão registrou 1.262 acidentes e 236 fatais, ou 18,70%. Isso não prova que o Maranhão seja o estado mais perigoso, porque falta o fluxo de veículos para comparar, mas mostra que olhar só para o volume esconde onde a gravidade se concentra. 

## Comuns de um lado, letais do outro
A colisão traseira lidera em volume, mas só 4,3% dos casos são fatais. Do outro lado estão a colisão frontal e o atropelamento de pedestre: 1.396 de 4.739 colisões frontais foram fatais, 29,46%, e 902 de 3.057 atropelamentos foram fatais, 29,51%. Ou seja, quase 1 em cada 3. O horário e o lugar também pesam. Em pleno dia, 5,1% dos acidentes são fatais. Na plena noite, 10,2%, e no amanhecer, 11,2%. No trecho rural, 9,1% são fatais, contra 4,6% no trecho urbano. A história começa a se desenhar: o perigo mora na combinação de tipo de acidente, escuridão e estrada fora da cidade. 

## A árvore de decisão juntou as peças
Na sétima unidade, uma árvore de decisão combinou as variáveis e transformou os achados soltos em regras. Para não apoiar conclusões em poucos casos, só entraram regras que cobrem pelo menos 1% dos acidentes, cerca de 725 registros. Quatro situações se destacaram. A primeira é a colisão frontal em trecho rural com causa registrada como contramão: 520 de 1.117 acidentes foram fatais, 46,6%. A segunda é o atropelamento de pedestre em trecho rural fora do pleno dia: 409 de 885, 46,2%. A terceira é a colisão frontal rural sem contramão: 660 de 2.242, 29,4%. A quarta é o atropelamento urbano fora do pleno dia: 321 de 1.133, 28,3%. 

## O número que resume o projeto
Juntas, essas quatro situações somam 5.377 acidentes, apenas 7,4% do total, mas concentram 1.910 acidentes fatais, 36,7% de todos os fatais de 2025. É esse o coração da história: uma fatia pequena dos acidentes responde por mais de um terço das mortes nas rodovias federais. Se a prevenção precisa escolher por onde começar, é por aí: colisão frontal em trecho rural e atropelamento de pedestre fora do pleno dia, no campo e na cidade. 

## Da análise para a comunicação
As unidades 8 e 9 cuidaram de transformar número em decisão. Os resultados viraram mensagens curtas, um relatório gerencial e uma apresentação executiva, sempre com três cuidados de escrita: toda proporção aparece com o denominador, frequência nunca é tratada como risco e associação nunca é vendida como causa. O fechamento incluiu inventário dos arquivos, auditoria das bases e revisão das regras, para garantir que relatório, dashboard e slides contem a mesma história, com os mesmos números. 

## O que os dados não dizem
Este projeto descreve associações, não causas. Dizer que a contramão aparece associada a 46,6% de fatalidade não prova, sozinho, o mecanismo de cada acidente. Os dados são de um único ano, a causa é registrada depois da apuração e não há informação de fluxo de veículos, iluminação de cada trecho ou efetivo de fiscalização. O modelo também não prevê o destino de um acidente individual: ele serve para enxergar grupos onde a gravidade se concentra. Antes de qualquer ação, é preciso localizar os trechos críticos e conferir as condições reais de cada um. 

## Fechamento
No fim, a história é esta: em 2025, morrer numa rodovia federal não foi um risco espalhado por igual. Ele se concentrou em poucas situações bem definidas, ligadas à colisão frontal no trecho rural e ao pedestre fora do pleno dia. O projeto começou com uma planilha de 72.529 linhas e terminou com um mapa claro de onde olhar primeiro. É isso que os dados sustentam, e é a partir daí que qualquer decisão de prevenção deveria começar.
