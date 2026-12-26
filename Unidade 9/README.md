# Unidade 9 - Fechamento do projeto

| Atividade | Arquivo |
|---|---|
| 1. Inventário e status | [`atividade1_inventario_projeto.md`](atividade1_inventario_projeto.md) |
| 2. Auditoria das bases | [`atividade2_auditoria_bases.md`](atividade2_auditoria_bases.md) |
| 3. Revisão das regras | [`atividade3_revisao_regras.md`](atividade3_revisao_regras.md) |
| 4. Fechamento e apresentação | `atividade4_fechamento_apresentacao.md` |

## Entregas finais

- `relatorio_gerencial.pdf` / `.docx`: relatório gerencial.
- `apresentacao_final.pptx`: apresentação executiva (10 slides).
- `arvore_decisao.png`: figura da árvore de decisão.
- [`storytelling_projeto.md`](storytelling_projeto.md): storytelling do projeto como um todo.

## Validação

Na raiz do repositório, depois de `pip install -r requirements.txt`:

```
python "Unidade 9/validar_entrega.py"
```

O script compara a base bruta e as bases tratadas com os valores de referência,
incluindo `id` único na base bruta e na analítica e o número de colunas das
bases tratadas (44 na analítica e 19 na modelável).

## Pendências conhecidas

- Abrir o dashboard v8 no Power BI Desktop, conferir 72.529, 5.210 e 7,18% e
  renomear o cartão de 8,33%, que é mortos por 100 acidentes, e não a taxa de
  acidentes fatais.
- Corrigir no arquivo-fonte do relatório analítico v6 da Unidade 5 os 5.209
  fatais, os 1.395 da colisão frontal, os 617 da colisão traseira e as 115 BRs,
  e exportar o PDF de novo. Os valores corretos são 5.210, 1.396, 619 e 114
  rodovias identificadas, além de 167 registros sem rodovia identificada.
