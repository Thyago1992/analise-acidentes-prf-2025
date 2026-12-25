# Unidade 9 · Atividade 4: Fechamento, submissão e apresentação

**Projeto:** Análise de Acidentes da PRF 2025 · **Autor:** Thyago Antonio Sampaio Valadares

**Situação em 25/12/2026:** documento de fechamento pronto; o pacote ainda tem pendências (seção 6).

## 1. Checklist final

"Conferido" ou "Confere" significa que o conteúdo foi comparado com arquivos de texto do repositório. "Falta conferir" significa que o arquivo existe (ou é esperado), mas não foi aberto nem executado.

| Item | Status | Prova ou o que falta |
|---|---|---|
| Plano analítico inicial | Falta conferir | `Unidade 1/01_compreensao_negocio.md`: confirmar pergunta central, público e matriz de perguntas |
| Consultas SQL documentadas | Parcial | Os CSVs de `Unidade 3/resultados/` trazem 72.529, 5.210 e 7,18%. Falta rodar o script do início ao fim |
| Notebook Python | Falta conferir | `Unidade 4/`: "Reiniciar e executar tudo" sem erro |
| Base analítica completa | Falta conferir | Rodar `validar_entrega.py` (linhas, alvo, km nulos) |
| Base modelável sem leakage | Falta conferir | Rodar `validar_entrega.py` (11 colunas proibidas) |
| Árvore de decisão | Falta conferir | `arvore_decisao.png`: imagem legível e parâmetros informados |
| Regras com Lift e Cobertura | Parcial | `Unidade 7/resultados/regras_ranqueadas.csv`. Ver a seção 3 |
| Relatório exploratório e bivariado | Falta conferir | `Unidade 5/`: todo percentual com denominador |
| Dashboard Power BI | Falta conferir | Abrir o `.pbix` v8 e comparar com a seção 2 |
| Relatório gerencial | Falta conferir | 5 a 8 páginas, com limitações declaradas |
| Apresentação executiva | Falta conferir | Ordem: problema, dados, método, achados, recomendações, limites |
| README do projeto | Falta conferir | Pedir a um colega que reproduza a taxa de 7,18% em 10 minutos |

## 2. Valores de referência do dashboard

| Filtro | Acidentes | Fatais | % fatal | Nos resultados SQL do repositório |
|---|---|---|---|---|
| Sem filtro | 72.529 | 5.210 | 7,18% | Confere (6.043 mortos na soma mensal) |
| UF = MG | 9.570 | 647 | 6,76% | Total e % conferem |
| UF = MA | 1.262 | 236 | 18,70% | Total e % conferem |
| Colisão frontal | 4.739 | 1.396 | 29,46% | Confere |
| Atropelamento de pedestre | 3.057 | 902 | 29,51% | Confere |
| Plena noite | 24.781 | 2.522 | 10,18% | Confere |
| Maio | 6.096 | 504 | 8,27% | Total e % conferem |

O total de 89.593 vítimas não aparece nos resultados conferidos; o script o calcula. Se o dashboard mostrar 8,33% sem filtro, a medida está dividindo mortos por acidentes.

## 3. Atenção antes de apresentar: as quatro regras

| Versão | Acidentes | Fatais |
|---|---|---|
| Regras 1 a 4 do CSV (colisão frontal rural sem contramão **excluindo** 18h-20h) | 4.857 de 72.529 (6,7%) | 1.786 de 5.210 (34,3%) |
| Roteiro da disciplina (quatro situações, sem citar a exclusão das 18h-20h) | 7,4% | 36,7% |

A diferença é compatível com juntar as folhas vizinhas 22 e 23, mas as contagens da folha 23 não foram conferidas. Verifique em `atividade3_revisao_regras.pdf` qual versão foi escolhida e use a mesma no relatório e no slide 9.

## 4. Roteiro de fala (cerca de 10 minutos)

| # | Slide | Fala | Tempo |
|---|---|---|---|
| 1 | Contexto e problema | "Em 2025, a PRF registrou 72.529 acidentes. Cerca de 1 em cada 14 teve morte, num total de 6.043 mortos. O que há em comum nos 5.210 acidentes fatais?" | 1 min |
| 2 | Dados | "São dados abertos da PRF, de janeiro a dezembro de 2025. Cada linha é um acidente." | 40 s |
| 3 | Método | "Seguimos o CRISP-DM. Cada etapa deixou um artefato no repositório." | 40 s |
| 4 | Preparação e alvo | "O alvo vale 1 quando há ao menos um morto. Retiramos do modelo o que já revela a resposta, como a classificação do acidente." | 1 min |
| 5 | Indicador principal | "A taxa geral é de 7,18%. É com ela que comparamos cada grupo." | 40 s |
| 6 | Análise bivariada | "A colisão traseira lidera em volume, com 4,3% de casos fatais. A colisão frontal e o atropelamento de pedestre passam de 29%." | 1 min 30 |
| 7 | Dashboard | "Minas Gerais tem mais acidentes: 9.570, com 6,76% fatais. O Maranhão tem 1.262, com 18,70% fatais. Volume e proporção respondem a perguntas diferentes." | 1 min 30 |
| 8 | Árvore | "A primeira divisão é a colisão frontal. Depois aparecem o atropelamento de pedestre, o trecho rural e o período do dia." | 1 min |
| 9 | Lift e Cobertura | "Quatro situações reúnem mais de um terço dos acidentes fatais: colisão frontal rural, com e sem contramão, e atropelamento fora do pleno dia, rural e urbano." | 1 min |
| 10 | Recomendações e limites | "Recomendamos localizar os trechos de colisão frontal rural e de atropelamento fora do pleno dia e avaliar medidas. Os dados mostram associação; sem fluxo de veículos e velocidade, não dá para falar em causa." | 1 min 30 |

A fala segue o esqueleto da disciplina e ainda não foi comparada com os slides de `apresentacao_final.pptx`.

## 5. Perguntas prováveis da banca

- **A contramão causa a morte?** Os dados mostram associação. Na colisão frontal rural com contramão, 520 de 1.117 acidentes são fatais (46,6%), contra 7,18% no geral.
- **A precisão do modelo é de 13%. Ele serve?** Não para prever um caso individual. Na classe fatal, a precisão é de 13,4% e o recall, de 71,7%. A árvore serve para descrever grupos.
- **Por que não usar o número de feridos?** Só é conhecido depois do acidente, junto com o desfecho. Seria vazamento de informação.
- **O Maranhão é o estado mais perigoso?** Tem a maior proporção de acidentes fatais entre os registrados. Comparar perigo exigiria o fluxo de veículos.
- **Por que Cobertura mínima de 1%?** É uma escolha do projeto para evitar regras apoiadas em poucos casos (cerca de 725 acidentes).
- **O que fariam com mais tempo?** Incluir o fluxo por trecho, comparar com 2024 e mapear os quilômetros onde as situações se repetem.

## 6. Pendências e submissão

- [ ] Rodar `python "Unidade 9/validar_entrega.py"` na raiz de uma cópia limpa.
- [ ] Executar o notebook e o SQL do início ao fim.
- [ ] Conferir o dashboard no Power BI Desktop.
- [ ] Decidir a versão das quatro regras (seção 3).
- [ ] Conferir relatório e slides com os números acima.
- [ ] Ensaiar duas vezes, cronometrando.
- [ ] Baixar o ZIP (Code > Download ZIP), abrir em outro computador e submeter.

## 7. Critérios de qualidade

- **Clareza:** tudo é encontrado pelo README.
- **Coerência:** relatório, dashboard e slides trazem os mesmos números.
- **Reprodutibilidade:** os códigos rodam em pasta limpa, sem caminhos fixos.
- **Utilidade prática:** a recomendação diz onde agir e o que validar antes.
