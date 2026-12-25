# 🚦 Análise de Acidentes da PRF - 2025
Projeto de Data Analytics com dados abertos da Polícia Rodoviária Federal (DATATRAN 2025).
**Autor:** Thyago Antonio Sampaio Valadares
## 🎯 Objetivo
Investigar fatores associados a acidentes com vítimas fatais, cruzando a variável-alvo `acidente_fatal` com UF, rodovia, município, mês, causa, tipo de acidente, fase do dia, condição meteorológica e tipo de pista.
## 📂 Conteúdo do repositório, por unidade
### 1️⃣ Unidade 1 - Compreensão do negócio
Documento que define o problema central, o objetivo analítico, o público-alvo, a variável-alvo, a classificação inicial das variáveis, as perguntas orientadoras, as hipóteses e as limitações do projeto. É a bússola das demais etapas.
📄 Documento em `Unidade 1/01_compreensao_negocio.md`
### 2️⃣ Unidade 2 - Exploração inicial em Excel
Planilha com a primeira leitura da base: dados importados, dicionário resumido, tabelas dinâmicas e gráficos exploratórios, além das observações registradas durante a exploração. Foi onde as primeiras hipóteses ganharam evidência antes de partir para SQL e Python.
- 📊 Planilha em `Unidade 2/modulo_02_excel_prf_thyago_antonio.xlsx`
- 📘 Documentação da etapa em `Unidade 2/README.md`
### 3️⃣ Unidade 3 - Consultas SQL
Consultas SQL sobre a base bruta, com resultados exportados em CSV.
- 🧾 Script comentado em `Unidade 3/modulo3_prf.sql`
- 🧾 Versão para SQLite padrão em `Unidade 3/modulo3_prf_sqlite.sql`
- 📘 Documentação da etapa em `Unidade 3/README_SQL.md`
- 📖 Dicionário de dados em `Unidade 3/dicionario_dados.md`
- 📁 Resultados em `Unidade 3/resultados/`
### 4️⃣ Unidade 4 - Preparação de dados em Python
Notebook executável que padroniza, trata e transforma a base bruta, cria a variável-alvo `acidente_fatal` e gera uma base analítica completa (para EDA e Power BI), uma base modelável sem data leakage e o dicionário das variáveis criadas.
- 🐍 Notebook em `Unidade 4/modulo4_preparacao_dados.ipynb`
- 📁 Bases geradas e dicionário das variáveis criadas em `Unidade 4/dados_tratados/`
- 📝 Decisões de tratamento em `Unidade 4/decisoes_tratamento_modulo4.md`
### 5️⃣ Unidade 5 - Análise de KPIs e apresentação de resultados
Apresentação com as cinco dimensões-chave do risco de fatalidade em rodovias federais (tipo de pista, causa do acidente, período do dia, condição climática e atropelamento de pedestres), com um painel-resumo comparando os piores cenários de cada KPI contra a taxa geral de letalidade. Atenção: o notebook de KPIs não é o que gera os gráficos dessa apresentação. Nele, o KPI 05 é a taxa de fatalidade por UF, e ele lê um arquivo `dados_prf.csv` que não está neste repositório.
- 📑 Apresentação em `Unidade 5/apresentacao_kpis_prf_2025-v5.pdf`
- 🐍 Notebook em `Unidade 5/PRF_2025_KPIs_Graficos_4.ipynb`
- 📄 Relatório analítico em `Unidade 5/relatorio-analitico-acidentes-prf-2025-v6.pdf` (e `relatorio-prf-2025-v6.md`)
- 📘 Documentação da etapa em `Unidade 5/README.md`
- 🐍 Notebook do relatório em dupla em `Unidade 5/analise_acidentes_prf_2025 (2).ipynb` (lê `atividade2_completo.xlsx`, que também não está neste repositório)

### 6️⃣ Unidade 6 - Dashboard em Power BI

Planejamento das perguntas do painel, dashboard em Power BI sobre os acidentes fatais e hipóteses levantadas a partir dos resultados.

- 📊 Dashboard em `Unidade 6/dashboard/dadosPRF2025_dashboard_v8.pbix`
- 🗃 Arquivo Power BI `Unidade 6/dashboard/dadosPRF2025.pbix`
- 📝 Planejamento e hipóteses em `Unidade 6/documentos/`
- 🖼 Telas do painel em `Unidade 6/capturas/`

### 7️⃣ Unidade 7 - Árvore de decisão e regras

Árvore de decisão para explicar os acidentes fatais, com auditoria das variáveis, avaliação do modelo, regras ordenadas por Lift e comparação com a análise exploratória. Os scripts partem da base bruta e usam 13 variáveis explicativas, sem variáveis de desfecho.

- 🐍 Scripts em `Unidade 7/scripts/`
- 📑 Relatórios em `Unidade 7/relatorios/`
- 📁 Tabelas, métricas e regras em `Unidade 7/resultados/`

### 8️⃣ Unidade 8 - Comunicação dos resultados

Mensagens sobre os principais resultados, sumário comentado do relatório e regras da árvore de decisão em linguagem gerencial.

- 💬 Mensagens em `Unidade 8/atividade1_mensagens_analiticas.pdf`
- 🗒 Sumário em `Unidade 8/atividade2_esqueleto_relatorio.pdf`
- 📄 Regras em `Unidade 8/atividade3_regras_gerenciais.pdf`

### 9️⃣ Unidade 9 - Fechamento do projeto

Inventário dos artefatos, auditoria das bases, revisão das regras, fechamento, relatório gerencial e apresentação executiva.

- ✅ Inventário em `Unidade 9/atividade1_inventario_projeto.pdf`
- 🔎 Auditoria em `Unidade 9/atividade2_auditoria_bases.pdf`
- 📏 Revisão das regras em `Unidade 9/atividade3_revisao_regras.pdf`
- 🏁 Fechamento e roteiro de apresentação em `Unidade 9/atividade4_fechamento_apresentacao.md`
- 🧪 Script de validação em `Unidade 9/validar_entrega.py`
- 📑 Relatório gerencial em `Unidade 9/relatorio_gerencial.pdf` (e `.docx`)
- 🎤 Apresentação executiva em `Unidade 9/apresentacao_final.pptx`
- 🌳 Figura da árvore em `Unidade 9/arvore_decisao.png`
- 📖 Storytelling do projeto em `Unidade 9/storytelling_projeto.pdf`
- 📘 Documentação da etapa em `Unidade 9/README.md`

#### 🔎 Auditoria das bases (atividade 2)

- A base analítica (72.529 linhas, 44 colunas) mantém as variáveis de desfecho, necessárias aos indicadores.
- A base modelável (72.529 linhas, 18 explicativas e o alvo) não contém `mortos`, `feridos`, `feridos_leves`, `feridos_graves`, `total_vitimas`, `indice_gravidade`, `acidente_grave`, `classificacao_acidente`, `ilesos`, `ignorados` nem `pessoas`, para evitar vazamento de dados.
- O alvo `acidente_fatal` vale 1 quando `mortos >= 1`: 5.210 fatais e 67.319 não fatais (7,18%), sem violações da regra.
- `causa_acidente` foi mantida com cautela, pois é registrada após a apuração do acidente.
- Os CSVs tratados usam `;` como separador e ponto decimal em `km`. Latitude e longitude continuam como texto com vírgula decimal na base analítica.
- O `id` é único na base bruta e na analítica, conferido pelo `validar_entrega.py`.

## 🗂 Estrutura do repositório
```
analise-acidentes-prf-2025/
├── README.md
├── Unidade 1/        # compreensão do negócio
├── Unidade 2/        # exploração inicial em Excel
├── Unidade 3/        # consultas SQL e resultados exportados
│   └── resultados/
├── Unidade 4/        # preparação de dados em Python
│   └── dados_tratados/
├── Unidade 5/        # análise de KPIs e apresentação de resultados
├── Unidade 6/        # dashboard em Power BI
│   ├── dashboard/
│   ├── documentos/
│   └── capturas/
├── Unidade 7/        # árvore de decisão e regras
│   ├── scripts/
│   ├── relatorios/
│   └── resultados/
├── Unidade 8/        # comunicação dos resultados
├── Unidade 9/        # fechamento do projeto
├── dados_brutos/     # CSV original da PRF (nunca sobrescrever)
└── requirements.txt  # dependências Python
```
## 🚀 Como reproduzir
Instale as dependências Python uma vez, na raiz do repositório: `pip install -r requirements.txt`.
### 1️⃣ Unidade 1 - Compreensão do negócio
1. Leia `Unidade 1/01_compreensao_negocio.md`. Não há código para executar.
### 2️⃣ Unidade 2 - Exploração em Excel
1. Abra `Unidade 2/modulo_02_excel_prf_thyago_antonio.xlsx`.
2. As tabelas dinâmicas e os gráficos já estão calculados sobre a aba `dados`. Se quiser recalcular, use Dados > Atualizar Tudo.
### 3️⃣ Unidade 3 - Consultas SQL
1. Importe `dados_brutos/acidentes2025.csv` no SQLite (ou SQLiteOnline) como tabela `acidentes_prf_2025`. O arquivo do repositório já está em UTF-8, com separador `;`.
2. No SQLiteOnline, rode `Unidade 3/modulo3_prf.sql`. Se a ferramenta mantiver o nome completo da coluna de clima (SQLite padrão), rode `Unidade 3/modulo3_prf_sqlite.sql`.
3. Os resultados batem com os arquivos já exportados em `Unidade 3/resultados/`. Com o script do SQLite padrão, só o cabeçalho da coluna de clima no resultado 13 sai com o nome completo.
### 4️⃣ Unidade 4 - Preparação de dados em Python
1. Abra `Unidade 4/modulo4_preparacao_dados.ipynb` num ambiente com pandas, numpy e matplotlib.
2. Rode todas as células em ordem.
3. As bases geradas devem bater com as já exportadas em `Unidade 4/dados_tratados/`.
### 5️⃣ Unidade 5 - Análise de KPIs
1. O notebook `Unidade 5/PRF_2025_KPIs_Graficos_4.ipynb` lê `dados_prf.csv` na mesma pasta, arquivo que não está neste repositório. Sem esse arquivo, ele não roda a partir do clone.
2. Nesse notebook, o KPI 05 é a taxa de fatalidade por UF. O KPI 05 da apresentação, atropelamento de pedestre, não está nele.
3. Os resultados consolidados da apresentação estão em `Unidade 5/apresentacao_kpis_prf_2025-v5.pdf`. O notebook do relatório em dupla também depende de arquivo fora do repositório, o `atividade2_completo.xlsx`.
### 6️⃣ Unidade 6 - Dashboard
1. Abra `Unidade 6/dashboard/dadosPRF2025_dashboard_v8.pbix` no Power BI Desktop (Windows). É a versão mais recente, ainda a validar.
2. Se a atualização pedir o arquivo de origem, ajuste em Transformar dados > Configurações da fonte.
3. Sem filtros, confira: 72.529 acidentes, 5.210 fatais, 7,18%. Se um cartão mostrar 8,33%, ele está dividindo mortos por acidentes (mortos por 100 acidentes) e precisa ser renomeado: não é a taxa de acidentes fatais.
### 7️⃣ Unidade 7 - Árvore e regras
1. Confirme que as dependências do `requirements.txt` estão instaladas.
2. Entre em `Unidade 7/resultados/` e rode `python ../scripts/arvore_decisao.py`, depois `avaliacao_modelo.py`, `regras_arvore_ranking.py` e `eda_vs_regras.py` do mesmo modo. Os scripts já leem a base em `dados_brutos/` e gravam as saídas na pasta atual, sobrescrevendo os resultados versionados e gerando arquivos extras que hoje não estão no repositório (por exemplo `importancia_variaveis.csv`, `regras_todas.csv`, `eda_taxas.csv` e `matriz_confusao.png`).
### 8️⃣ Unidade 8 - Comunicação dos resultados
1. Leia os três PDFs em `Unidade 8/`, na ordem das atividades. Não há código para executar.
### 9️⃣ Unidade 9 - Entregas finais
1. Consulte o inventário em `Unidade 9/atividade1_inventario_projeto.pdf`.
2. Rode `python "Unidade 9/validar_entrega.py"` na raiz do repositório para conferir os valores de referência. O script confere a base bruta, os filtros do dashboard, linhas, fatais e `km` da base analítica e linhas, colunas proibidas e fatais da base modelável. Ele também confere `id` único na base bruta e na analítica e o número de colunas das bases tratadas.
3. Leia `Unidade 9/relatorio_gerencial.pdf`.
4. Apresente `Unidade 9/apresentacao_final.pptx`, com o roteiro de `Unidade 9/atividade4_fechamento_apresentacao.md`.
## 📎 Mais detalhes
- Contexto e decisões de negócio: `Unidade 1/01_compreensao_negocio.md`
- Colunas e decisões técnicas: `Unidade 3/dicionario_dados.md` e `Unidade 4/decisoes_tratamento_modulo4.md`
- KPIs e análise de resultados: `Unidade 5/README.md`
- Resultados consolidados: `Unidade 9/relatorio_gerencial.pdf`
## 👤 Autor
Desenvolvido por **Thyago Antonio Sampaio Valadares**.
[![GitHub](https://img.shields.io/badge/GitHub-Thyago1992-181717?style=flat&logo=github)](https://github.com/Thyago1992)
