# 🚦 Análise de Acidentes da PRF - 2025

Quais fatores estão associados a acidentes com mortes nas rodovias federais? Projeto de análise de dados com os dados abertos da Polícia Rodoviária Federal (DATATRAN 2025), do entendimento do problema até o relatório e a apresentação.

**Tecnologias:** Excel · SQL (SQLite) · Python (pandas, matplotlib, scikit-learn) · Power BI · CRISP-DM

## 📊 Principais resultados

| Acidentes | Acidentes fatais | % de fatais | Mortos |
|---|---|---|---|
| 72.529 | 5.210 | 7,18% | 6.043 |

**Quatro situações reúnem 7,4% dos acidentes e 36,7% dos acidentes fatais:**

| Situação | % de fatais | Vezes a média |
|---|---|---|
| Colisão frontal em trecho rural, com contramão registrada | 46,6% | 6,48 |
| Atropelamento de pedestre em trecho rural, fora do pleno dia | 46,2% | 6,43 |
| Colisão frontal em trecho rural, sem contramão registrada | 29,4% | 4,10 |
| Atropelamento de pedestre em trecho urbano, fora do pleno dia | 28,3% | 3,94 |

Os resultados mostram associação, não causa.

![Painel em Power BI: fatores da gravidade](Unidade%206/capturas/destaque_fatores_gravidade.png)

📑 [Relatório gerencial](Unidade%209/relatorio_gerencial.pdf) · 🎤 [Apresentação executiva](Unidade%209/apresentacao_final.pptx) · 📖 [Storytelling do projeto](Unidade%209/storytelling_projeto.pdf)

## 📂 Etapas do projeto

| Unidade | Etapa | Onde começar |
|---|---|---|
| 1 | Compreensão do negócio | [Documento](Unidade%201/01_compreensao_negocio.md) |
| 2 | Exploração em Excel | [Documentação](Unidade%202/README.md) |
| 3 | Consultas SQL e dicionário de dados | [Documentação](Unidade%203/README_SQL.md) |
| 4 | Preparação dos dados em Python | [Decisões de tratamento](Unidade%204/decisoes_tratamento_modulo4.md) |
| 5 | Indicadores e relatório exploratório | [Documentação](Unidade%205/README.md) |
| 6 | Dashboard em Power BI | [Telas](Unidade%206/capturas) · [Arquivos](Unidade%206/dashboard) |
| 7 | Árvore de decisão e regras | [Relatórios](Unidade%207/relatorios) · [Scripts](Unidade%207/scripts) |
| 8 | Comunicação dos resultados | [Atividades](Unidade%208) |
| 9 | Fechamento e entregas finais | [Documentação](Unidade%209/README.md) |

A base original fica em `dados_brutos/` e nunca é sobrescrita.

## 🚀 Como reproduzir

Instale as dependências na raiz do repositório:

```
pip install -r requirements.txt
```

**Conferir os números principais**

```
python "Unidade 9/validar_entrega.py"
```

**SQL:** importe `dados_brutos/acidentes2025.csv` (UTF-8, separador `;`) como tabela `acidentes_prf_2025`. No SQLiteOnline, rode `Unidade 3/modulo3_prf.sql`; no SQLite padrão, `Unidade 3/modulo3_prf_sqlite.sql`.

**Preparação dos dados:** abra `Unidade 4/modulo4_preparacao_dados.ipynb` e rode todas as células em ordem.

**Árvore de decisão:** dentro de `Unidade 7/resultados/`, rode nesta ordem (os resultados salvos são sobrescritos):

```
python ../scripts/arvore_decisao.py
python ../scripts/avaliacao_modelo.py
python ../scripts/regras_arvore_ranking.py
python ../scripts/eda_vs_regras.py
```

**Dashboard:** abra `Unidade 6/dashboard/dadosPRF2025_dashboard_v8.pbix` no Power BI Desktop. Se a atualização pedir o arquivo de origem, ajuste em Transformar dados > Configurações da fonte.

## ⚠️ Limitações e pendências

- A base não informa fluxo de veículos, velocidade nem iluminação, e cobre apenas 2025.
- No dashboard, o cartão de 8,33 mostra mortos a cada 100 acidentes, e não a taxa de acidentes fatais (7,18%). O nome ainda precisa ser corrigido.
- O PDF do relatório analítico da Unidade 5 ainda traz alguns números antigos (5.209 fatais; o correto é 5.210).
- Os notebooks da Unidade 5 dependem de arquivos que não estão no repositório (`dados_prf.csv` e `atividade2_completo.xlsx`).

## 👤 Autor

**Thyago Antonio Sampaio Valadares**

[![GitHub](https://img.shields.io/badge/GitHub-Thyago1992-181717?style=flat&logo=github)](https://github.com/Thyago1992)
