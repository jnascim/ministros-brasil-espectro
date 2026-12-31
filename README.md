# O espectro político dos ministérios (1985–2027)

Divisão entre esquerda, centro e direita dos ministros com filiação partidária no Brasil, de Sarney aos nomes anunciados para Lula 4, com indicadores de ministros sem filiação e de mulheres: dados, classificação dos partidos e o código do vídeo.

![Espectro político dos ministérios, de Sarney a Lula 4](imagens/quadro_final.png)

Vídeo: [`video/ministros-por-espectro-filiados-1985-2027.mp4`](video/ministros-por-espectro-filiados-1985-2027.mp4) (1080×1350, 60 fps, 69 s, sem áudio).

A versão anterior, com percentuais sobre todos os ministros, está no [commit f2cf14f](https://github.com/jnascim/ministros-brasil-espectro/tree/f2cf14f44fb1ba5d16bc393ae62e8c063174749f).

Projeto irmão, com a divisão por UF: [ministros-brasil-uf](https://github.com/jnascim/ministros-brasil-uf).

## Classificação dos partidos

Usa as estimativas de Zucco e Power (2024), calculadas a partir de pesquisas com parlamentares de 1990 a 2021, numa escala de cerca de -1 (esquerda) a +1 (direita). Cada partido tem posição fixa, pela média das ondas disponíveis. O centro vai de -0,25 a +0,25, critério dos autores.

| Bloco | Partidos presentes nos ministérios |
|---|---|
| Esquerda | PT, PSB, PDT, PCdoB, PSOL, REDE, PPS |
| Centro | PMDB/MDB, PSDB, PV, PROS |
| Direita | PFL/DEM, PDS/PPB/PP, PL/PR, PTB, PSD, PSL, PRB/Republicanos, NOVO, PODE, PSC, PTR, União Brasil, Patriota |

- União Brasil e Patriota não estão na tabela dos autores; a classificação deles é própria.
- Siglas que mudaram de nome usam a série do partido na tabela. O PTR usa a do antigo Partido Progressista, seu sucessor.
- O "PP" do governo Itamar é esse antigo Partido Progressista, não o PP atual. Os dois ficam na direita.

Todos os valores estão em `dados/classificacao_partidos.csv`.

## Dados (`dados/`)

| Arquivo | Conteúdo |
|---|---|
| `classificacao_partidos.csv` | Bloco, média e estimativa de cada partido por onda |
| `serie_espectro_semestral.csv` | Ministros por bloco em cada retrato: `participacao` é sobre todos os titulares; `participacao_filiados`, só sobre os filiados (série do vídeo) |
| `serie_partido_semestral.csv` | O mesmo, por partido |
| `serie_genero_semestral.csv` | Mulheres entre os titulares em cada retrato |
| `ministros_1985-2027.xlsx` | Planilha completa, com todas as abas |
| `nomeacoes.csv`, `pessoas.csv`, `lula4_anunciados.csv` | Registros por nomeação, por pessoa e nomes anunciados |
| `sintese.csv`, `partido_por_governo.csv`, `uf_por_governo.csv` | Totais por governo |
| `metodo.csv` | Critérios, fontes e lacunas da base |

## Método

- **Retratos:** titulares em exercício a cada seis meses, aproximadamente, com interpolação entre eles no vídeo. O primeiro é de 45 dias após o início do governo e o último, de 30 dias antes do fim. Os percentuais diferem dos totais por governo, que somam todos os titulares.
- **Partido:** o da posse. Os percentuais do gráfico são só sobre os ministros com filiação partidária localizada; o número deles aparece ao lado ("filiados").
- **Indicadores:** "Sem filiação" e "Mulheres" são sobre todos os titulares. Ministros de partido não localizado não contam como sem filiação e aparecem à parte ("sem inform.").
- **Lula 4:** 41 nomes anunciados até 30/12/2026, com posse marcada para 05/01/2027.

## Limitações

- **A posição de MDB e PSDB pesa no resultado.** Com a estimativa de cada época, em vez da média do período, a direita passaria de 41% para 82% dos filiados em Temer e de 21% para 41% em Dilma 2 (médias dos retratos). Nos demais governos, a diferença é de até 4 pontos em cada bloco.
- **Bases pequenas:** Collor tem de 3 a 9 filiados por retrato e Bolsonaro, de 6 a 12. Um único ministro muda bastante o percentual.
- **Sarney:** cerca de um quarto dos ministros está sem partido localizado e fica fora do gráfico; o percentual sem filiação pode estar subestimado.
- **"Sem filiação"** indica falta de filiação na posse, não neutralidade política.
- A base parte das listas de gabinete da Wikipédia e de biografias da Wikipédia e do Wikidata, com conferência parcial em outras fontes. Não foi conferida linha a linha no Diário Oficial e pode ter omissões.

## Como gerar

Requer Python 3 e macOS (o vídeo usa a fonte Rockwell do sistema, que não está incluída aqui).

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python exportar_csv.py
```

```bash
.venv/bin/python gerar_video.py ministros.mp4
```

Para um quadro avulso (instante em segundos): `python gerar_video.py quadro 40 quadro.png`.

## Referência e créditos

Zucco, C.; Power, T. J. (2024). The Ideology of Brazilian Parties and Presidents: A Research Note on Coalitional Presidentialism Under Stress. *Latin American Politics and Society*, 66(1). [doi:10.1017/lap.2023.24](https://doi.org/10.1017/lap.2023.24). Estimativas da tabela C1, apêndice C.

Textos e dados derivados da Wikipédia (CC BY-SA 4.0) e do Wikidata (CC0). As fotos têm licenças próprias, listadas em [`fotos/CREDITOS.md`](fotos/CREDITOS.md).
