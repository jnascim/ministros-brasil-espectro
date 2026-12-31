# O espectro político dos ministérios (1985–2027)

Participação de esquerda, centro, direita e ministros sem partido nos gabinetes do Brasil, de Sarney aos nomes anunciados para Lula 4: dados, classificação dos partidos e o código do vídeo.

![Espectro político dos ministérios, de Sarney a Lula 4](imagens/quadro_final.png)

Vídeo: [`video/ministros-por-espectro-1985-2027.mp4`](video/ministros-por-espectro-1985-2027.mp4) (1080×1350, 60 fps, 69 s, sem áudio).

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
| `serie_espectro_semestral.csv` | Ministros por bloco em cada retrato (série do vídeo) |
| `serie_partido_semestral.csv` | O mesmo, por partido |
| `serie_genero_semestral.csv` | Mulheres entre os titulares em cada retrato |
| `ministros_1985-2027.xlsx` | Planilha completa, com todas as abas |
| `nomeacoes.csv`, `pessoas.csv`, `lula4_anunciados.csv` | Registros por nomeação, por pessoa e nomes anunciados |
| `sintese.csv`, `partido_por_governo.csv`, `uf_por_governo.csv` | Totais por governo |
| `metodo.csv` | Critérios, fontes e lacunas da base |

## Método

- **Retratos:** titulares em exercício a cada seis meses, aproximadamente, com interpolação entre eles no vídeo. O primeiro é de 45 dias após o início do governo e o último, de 30 dias antes do fim. Os percentuais diferem dos totais por governo, que somam todos os titulares.
- **Partido:** o da posse. Os percentuais são sobre todos os titulares, inclusive os sem partido e os de partido não localizado.
- **Lula 4:** 41 nomes anunciados até 30/12/2026, com posse marcada para 05/01/2027.

## Limitações

- **A posição de MDB e PSDB pesa no resultado.** Com a estimativa de cada época, em vez da média do período, a direita passaria de 29% para 58% em Temer e de 15% para 29% em Dilma 2 (médias dos retratos). Nos demais governos, a diferença é de até 3 pontos.
- **Sarney:** cerca de um quarto dos ministros está sem partido localizado.
- **"Sem partido"** indica falta de filiação na posse, não neutralidade política.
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
