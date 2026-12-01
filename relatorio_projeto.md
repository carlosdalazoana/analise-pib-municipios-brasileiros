
# Análise do PIB dos Municípios Brasileiros (2010–2023)

## 1. Apresentação do projeto

Este projeto tem como objetivo analisar a evolução do Produto Interno Bruto (PIB)
dos municípios brasileiros entre 2010 e 2023, identificando tendências,
diferenças regionais, concentração econômica e composição setorial.

A análise utiliza dados públicos do Instituto Brasileiro de Geografia e
Estatística (IBGE).

## 2. Fonte e descrição dos dados

**Fonte:** Instituto Brasileiro de Geografia e Estatística (IBGE).

**Base:** PIB dos Municípios — base de dados 2010–2023.

**Abrangência:** Brasil.

**Período:** 2010 a 2023.

A base original possui 77.965 registros e 43 colunas, abrangendo informações
econômicas e geográficas dos municípios brasileiros.

Após a preparação, foram estruturadas três tabelas:

| Tabela | Registros | Colunas |
|---|---:|---:|
| Fato Economia | 77.965 | 14 |
| Dim Município | 5.570 | 21 |
| Dim Ano | 14 | 3 |

As tabelas foram relacionadas por código do município e ano, permitindo
o cruzamento das informações econômicas, geográficas e temporais.

## 3. Preparação e qualidade dos dados

O processo de preparação contemplou:

- Leitura e inspeção da base original.
- Conversão dos campos econômicos para formatos numéricos.
- Padronização dos campos de identificação e referência temporal.
- Verificação de registros duplicados por município e ano.
- Verificação de valores ausentes e inconsistências.
- Validação da composição do PIB.
- Separação dos dados em tabelas fato e dimensões.

Foram identificadas três colunas derivadas:

- `PIB_milhoes`: PIB convertido de milhares para milhões de reais.
- `Decada`: década correspondente ao ano de referência.
- `Data_Referencia`: campo de data criado a partir do ano.

### Tratamento dos valores ausentes

Foram identificados valores ausentes em informações geográficas e econômicas.

Os campos setoriais de 2022 e 2023 não foram disponibilizados nessa publicação
da base do IBGE. Por esse motivo, esses valores foram preservados como ausentes,
sem substituição por zero.

Também foram preservados valores econômicos negativos encontrados na base,
evitando alterações indevidas nos dados originais.

### Validações realizadas

- Não foram identificadas duplicidades na combinação ano e código do município.
- Os campos econômicos passaram pela conversão numérica sem valores inválidos.
- A validação da relação entre PIB, Valor Adicionado Total e Impostos não
  apresentou diferenças superiores a 0,01 em milhares de reais nas linhas
  completas analisadas.
- Os relacionamentos entre as três tabelas foram validados sem perda de registros.

## 4. Análise Exploratória de Dados (EDA)

### 4.1 Evolução do PIB brasileiro (2010–2023)

A análise da evolução anual do PIB brasileiro identificou crescimento nominal
ao longo do período analisado.

O PIB passou de R$ 3.885,85 bilhões em 2010 para R$ 10.943,35 bilhões em 2023,
representando crescimento nominal acumulado de 181,62%.

Entre os principais resultados:

- O maior crescimento anual da série ocorreu em 2021, com 18,43%.
- Em 2020, o crescimento nominal foi de 2,98%.
- Em 2023, o crescimento nominal foi de 8,57%.

**Insight:** os resultados demonstram a expansão do PIB nominal brasileiro
no período analisado.

**Observação:** os valores não foram corrigidos pela inflação. Portanto,
o crescimento apresentado é nominal e não representa crescimento real
da economia.

### 4.2 Participação das grandes regiões no PIB brasileiro (2023)

| Região | PIB (R$ bilhões) | Participação |
|---|---:|---:|
| Sudeste | 5.799,49 | 53,00% |
| Sul | 1.834,42 | 16,76% |
| Nordeste | 1.513,06 | 13,83% |
| Centro-Oeste | 1.159,83 | 10,60% |
| Norte | 636,55 | 5,82% |

**Insights:**

- O Sudeste concentra 53% do PIB nacional.
- Sul e Nordeste ocupam a segunda e terceira posições.
- A Região Norte apresenta a menor participação.
- O Sudeste representa mais da metade da economia brasileira.

### 4.3 Composição setorial da economia brasileira (2021)

| Setor | Valor Adicionado (R$ bilhões) | Participação |
|---|---:|---:|
| Serviços | 3.910,16 | 50,69% |
| Indústria | 1.993,80 | 25,85% |
| Administração Pública | 1.218,96 | 15,80% |
| Agropecuária | 591,08 | 7,66% |
| **Total** | **7.714,00** | **100,00%** |

**Insights:**

- Serviços representa mais da metade do Valor Adicionado.
- A Indústria ocupa a segunda posição.
- Administração Pública representa 15,80%.
- A Agropecuária apresenta participação de 7,66%.
- Serviços e Indústria juntos representam 76,54%.

A análise utiliza 2021 porque os dados setoriais de 2022 e 2023
não estão disponíveis nessa publicação.

### 4.4 Municípios com maior PIB (2023)

| Município | Região | PIB (R$ bilhões) |
|---|---|---:|
| São Paulo | Sudeste | 1.066,83 |
| Rio de Janeiro | Sudeste | 418,46 |
| Brasília | Centro-Oeste | 365,67 |
| Maricá | Sudeste | 134,09 |
| Belo Horizonte | Sudeste | 130,20 |
| Manaus | Norte | 127,65 |
| Curitiba | Sul | 120,07 |
| Osasco | Sudeste | 119,40 |
| Porto Alegre | Sul | 104,74 |
| Guarulhos | Sudeste | 97,56 |

Os dez municípios somam R$ 2.684,67 bilhões, equivalentes a 24,53%
do PIB nacional em 2023.

**Insights:**

- São Paulo lidera o ranking, com PIB de R$ 1.066,83 bilhões.
- Seis dos dez municípios pertencem à Região Sudeste.
- Os dez maiores municípios concentram quase um quarto do PIB nacional.

### 4.5 Municípios com maior PIB per capita (2023)

| Município | Região | PIB per capita (R$) |
|---|---|---:|
| Saquarema | Sudeste | 722.441,52 |
| São Francisco do Conde | Nordeste | 684.319,23 |
| Maricá | Sudeste | 679.714,48 |
| Paulínia | Sudeste | 606.740,73 |
| Presidente Kennedy | Sudeste | 537.982,68 |
| Ilhabela | Sudeste | 424.535,26 |
| Santa Rita do Trivelato | Centro-Oeste | 409.443,67 |
| Louveira | Sudeste | 388.732,46 |
| São João da Barra | Sudeste | 382.417,42 |
| Extrema | Sudeste | 377.790,63 |

**Estatísticas nacionais:**

| Indicador | Valor |
|---|---:|
| Municípios analisados | 5.570 |
| Média | R$ 40.342,48 |
| Mediana | R$ 29.894,62 |
| Desvio padrão | R$ 40.713,49 |
| Mínimo | R$ 7.201,70 |
| Máximo | R$ 722.441,52 |

**Insights:**

- Saquarema apresenta o maior PIB per capita.
- Oito dos dez municípios do ranking pertencem à Região Sudeste.
- A média é superior à mediana, indicando influência de valores elevados.
- Existe grande diferença entre os municípios brasileiros nesse indicador.

**Observação:** PIB per capita é um indicador econômico calculado pela
divisão do PIB pela população. Não representa salário médio ou renda
individual dos habitantes.

## 5. Visualização de dados

Foi desenvolvido um dashboard interativo no Looker Studio para apresentar
os principais resultados da análise.

O painel contempla:

- Evolução anual do PIB brasileiro.
- Indicadores de PIB e PIB per capita.
- Ranking dos municípios por PIB.
- Ranking dos municípios por PIB per capita.
- Composição setorial do Valor Adicionado.
- PIB por grande região.
- Filtro interativo por grande região.

As visualizações permitem explorar os dados e comparar os resultados
de forma mais intuitiva.
Link: https://datastudio.google.com/reporting/aabb31e4-021f-4337-9069-9a9aaefd75cf

## 6. Conclusão

A análise do PIB dos municípios brasileiros entre 2010 e 2023 revelou
crescimento nominal da economia nacional, concentração regional da atividade
econômica e diferenças expressivas entre os municípios.

A Região Sudeste apresentou a maior participação no PIB brasileiro em 2023.
Na composição setorial analisada para 2021, o setor de Serviços foi o principal
componente do Valor Adicionado.

Também foi observada concentração econômica nos dez municípios com maior PIB,
que juntos representaram 24,53% do total nacional.

A análise do PIB per capita demonstrou diferenças relevantes entre os
municípios, reforçando a importância de observar indicadores complementares
para compreender a estrutura econômica brasileira.

O projeto permitiu aplicar etapas fundamentais de um processo de análise
de dados, desde a seleção e preparação da base até a exploração dos dados
e a construção de um dashboard interativo.

## 7. Referência

INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA (IBGE).
Produto Interno Bruto dos Municípios — Base de dados 2010–2023.

Disponível em:
https://www.ibge.gov.br/estatisticas/economicas/contas-nacionais/9088-produto-interno-bruto-estadual.html

Acesso em: 1 dez. 2026.
