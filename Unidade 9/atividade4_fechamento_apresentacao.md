# Unidade 9 · Atividade 4: Fechamento, submissão e apresentação

**Projeto:** Análise de Acidentes da PRF 2025 · **Autor:** Thyago Antonio Sampaio Valadares

**Situação em 25/12/2026:** o pacote ainda tem pendências (seção 6).

## 1. Checklist final

"Conferido" significa que o conteúdo foi lido e comparado. "Falta conferir" significa que o arquivo não foi aberto nem executado.

| Item | Status | Prova ou o que falta |
|---|---|---|
| Plano analítico inicial | Falta conferir | `Unidade 1/01_compreensao_negocio.md`: pergunta central, público e matriz de perguntas |
| Consultas SQL documentadas | Parcial | Os CSVs de `Unidade 3/resultados/` trazem 72.529, 5.210 e 7,18%. Falta rodar o script |
| Notebook Python | Falta conferir | `Unidade 4/`: "Reiniciar e executar tudo" sem erro |
| Base analítica completa | Falta conferir | Rodar `validar_entrega.py` e confirmar `id` único, que o script não testa |
| Base modelável sem leakage | Falta conferir | Rodar `validar_entrega.py`. O script não confere o número de colunas |
| Árvore de decisão | Conferido no relatório | Anexo com a árvore e parâmetros informados. A figura fica pequena na página; conferir `arvore_decisao.png` |
| Regras com Lift e Cobertura | Conferido | `atividade3_revisao_regras.pdf`: 4 regras com interpretação e cautela |
| Relatório exploratório e bivariado | Falta conferir | `Unidade 5/`: todo percentual com denominador. O PDF v6 ainda traz 5.209 fatais, 1.395 na frontal, 617 na traseira e 115 BRs |
| Dashboard Power BI | Falta conferir | Abrir o `.pbix` v8, comparar com a seção 2 e renomear o cartão de 8,33% |
| Relatório gerencial | Conferido | 5 páginas, com limitações, e regras iguais às da Atividade 3 |
| Apresentação executiva | Conferido | Ordem adequada e slide 8 igual à Atividade 3 |
| README do projeto | Falta conferir | Pedir a um colega que reproduza a taxa de 7,18% em 10 minutos |

## 2. Valores de referência do dashboard

| Filtro | Acidentes | Fatais | % fatal |
|---|---|---|---|
| Sem filtro | 72.529 | 5.210 | 7,18% |
| UF = MG | 9.570 | 647 | 6,76% |
| UF = MA | 1.262 | 236 | 18,70% |
| Colisão frontal | 4.739 | 1.396 | 29,46% |
| Atropelamento de pedestre | 3.057 | 902 | 29,51% |
| Plena noite | 24.781 | 2.522 | 10,18% |
| Maio | 6.096 | 504 | 8,27% |

Sem filtro: 6.043 mortos e 89.593 vítimas. Se aparecer 8,33%, a medida está dividindo mortos por acidentes: é mortos por 100 acidentes, e o cartão precisa ser renomeado antes da entrega.

## 3. Versão oficial das regras (Atividade 3)

| Regra | Fatais no grupo | Cobertura | Lift |
|---|---|---|---|
| R1. Frontal rural, causa "contramão" | 520 de 1.117 (46,6%) | 1,54% | 6,48 |
| R2. Atropelamento rural, fora do pleno dia | 409 de 885 (46,2%) | 1,22% | 6,43 |
| R3. Frontal rural, sem contramão (folhas 22 + 23) | 660 de 2.242 (29,4%) | 3,09% | 4,10 |
| R4. Atropelamento urbano, fora do pleno dia | 321 de 1.133 (28,3%) | 1,56% | 3,94 |

Conjunto: 5.377 acidentes (7,4%) e 1.910 fatais (36,7%). R1, R2, R4 e a folha 22 foram conferidas em `Unidade 7/resultados/regras_ranqueadas.csv`. Os números da folha 23, o Lift no teste da R3 e do conjunto e os intervalos de confiança vêm do gabarito do módulo. Os scripts não foram executados novamente nesta revisão.

## 4. Roteiro de fala (cerca de 10 minutos)

| # | Slide | Fala | Tempo |
|---|---|---|---|
| 1 | 1 em cada 14 tem morte | "Em 2025, a PRF registrou 72.529 acidentes. Em 5.210 houve morte, num total de 6.043 mortos. O que está associado a esses casos?" | 1 min |
| 2 | Dados abertos da PRF | "A fonte é o DATATRAN. Cada linha é um acidente. O alvo vale 1 quando há pelo menos um morto." | 40 s |
| 3 | CRISP-DM | "Seguimos seis fases, e cada uma deixou um artefato no repositório." | 40 s |
| 4 | Duas bases | "A base analítica alimenta a exploração e o painel. Para a árvore, os scripts partem da base bruta e selecionam 13 variáveis sem o que já revela a resposta. A base modelável, com 18 explicativas e o alvo, registra essa separação, mas não é o arquivo lido pelos scripts." | 1 min |
| 5 | 7,18% é a régua | "A taxa geral é de 7,18%. É com ela que comparamos cada grupo." | 40 s |
| 6 | Comuns e letais | "A traseira lidera em volume, com 4,3% de fatais. A frontal e o atropelamento de pedestre têm 29,5%." | 1 min 30 |
| 7 | Fora do pleno dia e das cidades | "Em pleno dia, 5,1% são fatais; na plena noite, 10,2%; no amanhecer, 11,2%. No trecho rural, 9,1%, contra 4,6% no urbano." | 1 min 30 |
| 8 | Quatro situações | "A árvore de decisão aponta quatro situações com 7,4% dos acidentes e 36,7% dos fatais: colisão frontal rural, com e sem contramão, e atropelamento fora do pleno dia, rural e urbano." | 1 min 30 |
| 9 | Onde começar | "São três ações a avaliar. Antes, é preciso localizar os trechos e conferir fluxo, iluminação e efetivo." | 1 min |
| 10 | Limites | "São associações, não causas, de um único ano. O modelo descreve grupos e não prevê casos individuais." | 1 min |

## 5. Perguntas prováveis da banca

- **A contramão causa a morte?** Os dados mostram associação: 520 de 1.117 acidentes desse grupo são fatais (46,6%), contra 7,18% no geral.
- **A precisão do modelo é de 13,4%. Ele serve?** Não para prever um caso individual. O recall na classe fatal é de 71,7%, e a árvore serve para descrever grupos.
- **Por que não usar o número de feridos?** Só é conhecido depois do acidente. Seria vazamento de informação.
- **Por que juntar as folhas 22 e 23?** São vizinhas, do mesmo ramo, e a folha 23 sozinha tem menos de 1% de Cobertura.
- **O Maranhão é o estado mais perigoso?** Tem a maior proporção de fatais entre os registrados. Comparar perigo exigiria o fluxo de veículos.
- **Por que Cobertura mínima de 1%?** É uma escolha do projeto para evitar regras apoiadas em poucos casos (cerca de 725 acidentes).

## 6. Pendências e submissão

- [ ] Rodar `python "Unidade 9/validar_entrega.py"` em uma cópia limpa e confirmar `id` único na base analítica.
- [ ] Executar o notebook e o SQL do início ao fim.
- [ ] Conferir o dashboard no Power BI Desktop e renomear o cartão de 8,33%.
- [ ] Corrigir no arquivo-fonte do relatório v6 da Unidade 5 os 5.209 fatais, os 1.395 da frontal, os 617 da traseira e as 115 BRs, e exportar o PDF de novo.
- [ ] Pedir a um colega que reproduza a taxa de 7,18% pelo README em 10 minutos.
- [ ] Ensaiar duas vezes, cronometrando.
- [ ] Baixar o ZIP, abrir em outro computador e submeter.
