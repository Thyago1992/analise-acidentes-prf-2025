# Unidade 5, Módulo 2: PRF 2025 - Acidentes e Letalidade nas Rodovias Federais

Esta pasta reúne duas entregas independentes sobre o mesmo tema: a letalidade dos acidentes de trânsito nas rodovias federais brasileiras em 2025, com base nos dados abertos da Polícia Rodoviária Federal (PRF), a segunda delas também cruzada com estimativas de população do IBGE.

**Período analisado (ambas as entregas):** Janeiro a Dezembro de 2025
**Total de ocorrências:** 72.529
**Taxa geral de letalidade:** 7,18%

## Conteúdo da Pasta

| Arquivo | Descrição | Autoria |
|---|---|---|
| `apresentacao_kpis_prf_2025-v5.pdf` | Apresentação em slides com os 5 KPIs de letalidade, gráficos e análises | Francisco Lucas, Thyago Antonio & Alex Lopes |
| `PRF_2025_KPIs_Graficos_4.ipynb` | Notebook de KPIs em que o KPI 05 é a taxa de fatalidade por UF, diferente do KPI 05 da apresentação. Lê `dados_prf.csv`, que não está neste repositório | Francisco Lucas, Thyago Antonio & Alex Lopes |
| `relatorio-analitico-acidentes-prf-2025-v6.pdf` | Relatório analítico (EDA) individual sobre acidentes e mortes nas rodovias federais, com análise geográfica, temporal, bivariada e correlação de Pearson | Thyago Antonio Sampaio Valadares |
| `relatorio-prf-2025-v6.md` | Relatório analítico em dupla sobre o mesmo tema (volume, letalidade, risco por habitante, tipo de colisão, rodovia, sazonalidade e correlação) | Alex Lopes & Thyago Antonio |
| `analise_acidentes_prf_2025 (2).ipynb` | Notebook que lê a planilha `atividade2_completo.xlsx` e reproduz as tabelas do relatório em dupla. A planilha não está neste repositório, então ele não roda só a partir do clone | Alex Lopes & Thyago Antonio |

## Entrega 1: Apresentação dos 5 KPIs

Autores: Francisco Lucas, Thyago Antonio & Alex Lopes
Fonte de dados citada na apresentação: `dados_abertos_prf-datatran2025.csv`. O notebook de KPIs lê outro arquivo, `dados_prf.csv`, extraído da aba de dados da planilha. Nenhum dos dois está neste repositório. A base bruta equivalente do projeto é `../dados_brutos/acidentes2025.csv`, em outro formato de separador e decimal, então não é uma troca direta de arquivo.
Indicador base: 5.210 acidentes com pelo menos 1 óbito confirmado

Identifica cinco dimensões-chave que influenciam a taxa de fatalidade em acidentes de trânsito nas rodovias federais, com o objetivo de subsidiar a priorização de políticas públicas e alocação de recursos.

### Os 5 KPIs da apresentação

No notebook `PRF_2025_KPIs_Graficos_4.ipynb`, os quatro primeiros KPIs são os mesmos temas, mas o KPI 05 é a taxa de fatalidade por UF, e não o atropelamento de pedestre abaixo.

1. **Taxa de Fatalidade por Tipo de Pista** (Engenharia Viária)
   Pista simples apresenta letalidade de 9,86%, o dobro da pista dupla (4,88%).

2. **Taxa de Fatalidade por Causa do Acidente** (Fator Humano)
   "Transitar na contramão" combina alto volume e alta letalidade (29,74%).

3. **Taxa de Fatalidade por Período do Dia** (Escalonamento e Turnos)
   Amanhecer (11,20%) e Plena Noite (10,18%) concentram o dobro da letalidade do Pleno Dia (5,07%).

4. **Taxa de Fatalidade por Condição Climática** (Sazonalidade)
   Nevoeiro/Neblina apresenta letalidade de 10,85%, bem acima de condições como sol (5,88%).

5. **Atropelamento Fatal de Pedestre** (Vulnerabilidade Física)
   Letalidade média de 29,51%, chegando a 40,05% em áreas rurais.

Os fatores comportamentais (condutas graves como contramão) e de vulnerabilidade física (atropelamento de pedestres em área rural) apresentam impacto muito maior na letalidade do que fatores estruturais (tipo de pista) ou climáticos (neblina): respectivamente 4,1x e 5,6x acima da taxa global.

## Entrega 2: Relatórios Analíticos (individual e em dupla)

Fonte de dados: PRF 2025 e IBGE 2025 (`relatorio-analitico-acidentes-prf-2025-v6.pdf`) e `atividade2_completo.xlsx` (`relatorio-prf-2025-v6.md`)
Indicador base: 5.210 acidentes fatais, 6.043 óbitos, letalidade nacional de 7,18%, média de 1,16 morto por acidente fatal

Os dois relatórios seguem a mesma base de dados e chegam às mesmas conclusões centrais, com o relatório em dupla ampliando a análise (correlação de Pearson, casos particulares por UF, concentração por rodovia).

### Principais achados

- **Volume e letalidade contam histórias diferentes.** Minas Gerais e Santa Catarina lideram em número de acidentes, mas com letalidade baixa. Estados do Norte e Nordeste (Maranhão, Pará, Roraima) têm bem menos acidentes, porém letalidade de até 18,7%, cerca de 4x a de Santa Catarina (4,6%).
- **O tipo de colisão explica a gravidade melhor do que o estado.** Colisão frontal e atropelamento de pedestre somam apenas 10,75% dos acidentes, mas concentram 46% das mortes (letalidade de 29,5% em ambos, contra 4,3% da colisão traseira, o tipo mais comum).
- **Risco por habitante e letalidade são medidas distintas.** Tocantins e Mato Grosso têm o maior risco de morte por 100 mil habitantes (6,4 e 6,2), enquanto Maranhão, Pará e Roraima têm a maior letalidade por acidente (18,7%, 17,3% e 16,2%).
- **Sazonalidade:** dezembro concentra o maior volume de acidentes (6.788), mas maio é o mês mais letal (8,3%). Feriados prolongados são uma hipótese a verificar.
- **Correlação de Pearson:** acidentes por 100 mil habitantes correlacionam negativamente com letalidade (r = -0,55) e positivamente com mortos por 100 mil habitantes (r = +0,73): estados com mais acidentes por habitante tendem a ter menor letalidade, mas mais mortes por habitante.

## Metodologia

- **Fonte de dados:** Dados Abertos de Acidentes da PRF, complementados por estimativas populacionais do IBGE (nos relatórios analíticos)
- **Volume:** 72.529 ocorrências registradas em rodovias federais no ano de 2025
- **Indicador base:** acidentes com pelo menos 1 óbito (5.210). O PDF do relatório analítico v6 ainda registra 5.209, com 1.395 fatais em colisão frontal e 617 em colisão traseira. Os valores corretos são 5.210 no total, 1.396 na frontal e 619 na traseira. Esse PDF também fala em 115 BRs, contando o `br = 0` dos 167 registros sem rodovia identificada: são 114 rodovias identificadas.
- **Arquivos-fonte fora do repositório:** `dados_abertos_prf-datatran2025.csv`, `dados_prf.csv` e `atividade2_completo.xlsx` não estão neste repositório.
