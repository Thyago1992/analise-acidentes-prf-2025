# Dicionário de Dados: acidentes_prf_2025

Fonte: Dados Abertos da PRF - DATATRAN 2025
Autor: Thyago Antonio Sampaio Valadares

São 30 colunas no total. Na tabela, `latitude / longitude` e
`regional / delegacia / uop` estão agrupadas em uma linha cada.

| Coluna | Descrição |
|---|---|
| id | Identificador único da ocorrência |
| data_inversa | Data do acidente (AAAA-MM-DD) |
| dia_semana | Dia da semana do acidente |
| horario | Horário do acidente |
| uf | Unidade da Federação |
| br | Número da rodovia federal |
| km | Quilômetro da rodovia onde ocorreu o acidente |
| municipio | Município onde ocorreu o acidente |
| causa_acidente | Causa declarada do acidente |
| tipo_acidente | Tipo do acidente (colisão, atropelamento, tombamento etc.) |
| classificacao_acidente | Gravidade declarada (com vítimas fatais, feridos, etc.) |
| fase_dia | Período do dia (pleno dia, plena noite, amanhecer, anoitecer) |
| sentido_via | Sentido do tráfego no momento do acidente |
| condicao_metereo | Condição meteorológica (nome como ficou na importação registrada: ver observação abaixo) |
| tipo_pista | Tipo de pista (simples, dupla, múltipla) |
| tracado_via | Traçado da via (reta, curva, cruzamento etc.) |
| uso_solo | Se a via está em área urbana (Sim) ou rural (Não) |
| pessoas | Total de pessoas envolvidas |
| mortos | Total de mortos na ocorrência |
| feridos_leves | Total de feridos leves |
| feridos_graves | Total de feridos graves |
| ilesos | Total de pessoas ilesas |
| ignorados | Total de pessoas com estado ignorado |
| feridos | Total de feridos (leves + graves) |
| veiculos | Total de veículos envolvidos |
| latitude / longitude | Coordenadas geográficas do acidente |
| regional / delegacia / uop | Unidades administrativas da PRF responsáveis pela via |

## Coluna derivada (criada no script)

| Coluna | Descrição |
|---|---|
| acidente_fatal | Flag binária: 1 quando mortos >= 1, 0 caso contrário. Criada na view `vw_acidentes_base` |

## Observações

- **Encoding**: o CSV original da PRF vem em ISO-8859-1 (Latin-1). O arquivo
  do repositório já foi convertido para UTF-8, pra evitar caracteres
  corrompidos na importação.
- **Nome da coluna de clima**: na importação registrada, "condicao_metereologica"
  (22 caracteres) ficou "condicao_metereo" (16 caracteres) no banco, mas
  "classificacao_acidente", também com 22 caracteres, manteve o nome completo.
  Não é um corte geral em 16 caracteres. Confira o nome real depois de
  importar: com o nome completo, use `modulo3_prf_sqlite.sql`.
- **Tipos de coluna**: a maioria das colunas foi importada como TEXT. A
  coluna `mortos` foi importada como INTEGER de verdade, então as consultas
  não precisam de CAST nela.
- **Critério de corte**: as consultas de letalidade por categoria usam
  `HAVING COUNT(*) >= 100` como volume mínimo, pra evitar comparar
  categorias com poucos registros (que distorceriam o percentual). O top 30
  de rodovias, o top 30 de municípios, a evolução mensal e as views
  consolidadas não usam esse corte.
- **Coluna br**: não há valores nulos ou vazios, mas em 167 registros `br`
  vale 0, sem rodovia identificada e sem mortos. Para contar rodovias ou
  montar ranking por BR, exclua o zero: são 114 rodovias identificadas.
