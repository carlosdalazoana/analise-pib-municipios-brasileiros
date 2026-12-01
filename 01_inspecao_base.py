# =====================================================
# PROJETO FINAL - PIB DOS MUNICÍPIOS (IBGE)
# ETAPA 1 - INSPEÇÃO DA BASE
# =====================================================

from pathlib import Path

# Caminho da base original
caminho_base = (
    Path(__file__).parent
    / "base_de_dados_2010_2023_txt"
    / "PIB dos Municípios - base de dados 2010-2023.txt"
)

# Verificar se o arquivo existe
if caminho_base.exists():

    print("Arquivo encontrado com sucesso!")
    print(f"Nome: {caminho_base.name}")
    print(f"Tamanho: {caminho_base.stat().st_size / (1024 * 1024):.2f} MB")

else:
    print("Arquivo não encontrado. Verifique o caminho.")

# Verificar instalação do Pandas
try:
    import pandas as pd

    print("\nPandas instalado com sucesso!")
    print(f"Versão: {pd.__version__}")

except ImportError:
    print("\nPandas ainda não está instalado.")

# =====================================================
# LEITURA DA BASE DO IBGE - LARGURA FIXA
# =====================================================

# Posições iniciais dos 43 campos no layout oficial
posicoes = [
    1, 6, 8, 21, 24, 27, 47, 55, 96, 183,
    188, 229, 235, 276, 283, 350, 361, 366,
    402, 413, 421, 489, 517, 525, 612, 645,
    665, 670, 762, 806, 811, 816, 821, 840,
    859, 878, 897, 916, 935, 954, 973, 1068,
    1163
]

# Nomes dos campos
colunas = [
    "Ano",
    "Codigo_Grande_Regiao",
    "Nome_Grande_Regiao",
    "Codigo_UF",
    "Sigla_UF",
    "Nome_UF",
    "Codigo_Municipio",
    "Nome_Municipio",
    "Regiao_Metropolitana",
    "Codigo_Mesorregiao",
    "Nome_Mesorregiao",
    "Codigo_Microrregiao",
    "Nome_Microrregiao",
    "Codigo_Regiao_Geografica_Imediata",
    "Nome_Regiao_Geografica_Imediata",
    "Municipio_Regiao_Geografica_Imediata",
    "Codigo_Regiao_Geografica_Intermediaria",
    "Nome_Regiao_Geografica_Intermediaria",
    "Municipio_Regiao_Geografica_Intermediaria",
    "Codigo_Concentracao_Urbana",
    "Nome_Concentracao_Urbana",
    "Tipo_Concentracao_Urbana",
    "Codigo_Arranjo_Populacional",
    "Nome_Arranjo_Populacional",
    "Hierarquia_Urbana",
    "Hierarquia_Urbana_Principais_Categorias",
    "Codigo_Regiao_Rural",
    "Nome_Regiao_Rural",
    "Regiao_Rural_Classificacao_Nucleo",
    "Amazonia_Legal",
    "Semiarido",
    "Cidade_Regiao_Sao_Paulo",
    "VA_Agropecuaria",
    "VA_Industria",
    "VA_Servicos_exceto_APU",
    "VA_APU",
    "VA_Total",
    "Impostos",
    "PIB",
    "PIB_per_capita",
    "Atividade_Maior_VA",
    "Atividade_Segundo_Maior_VA",
    "Atividade_Terceiro_Maior_VA"
]

# Construir posições de início e fim dos campos
colspecs = [
    (inicio - 1, fim - 1)
    for inicio, fim in zip(posicoes, posicoes[1:] + [1257])
]

print("\nCARREGANDO BASE DO IBGE...")

df = pd.read_fwf(
    caminho_base,
    colspecs=colspecs,
    names=colunas,
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

# Conferência da leitura
print("\nBASE CARREGADA COM SUCESSO!")
print(f"Linhas: {df.shape[0]}")
print(f"Colunas: {df.shape[1]}")

print("\nPRIMEIRAS 3 LINHAS:")
print(df.head(3).to_string(index=False))

print("\nANOS DISPONÍVEIS:")
print(df["Ano"].value_counts().sort_index().to_string())

# =====================================================
# VALIDAÇÃO DA INTEGRIDADE DA BASE
# =====================================================

print("\n" + "=" * 50)
print("VALIDAÇÃO DA BASE")
print("=" * 50)

# 1. Municípios distintos
print("\nMunicípios distintos:")
print(df["Codigo_Municipio"].nunique())

# 2. Verificar duplicidades
duplicados = df.duplicated(
    subset=["Ano", "Codigo_Municipio"]
).sum()

print("\nRegistros duplicados (Ano + Município):")
print(duplicados)

# 3. Verificar valores ausentes nos campos principais
campos_principais = [
    "Ano",
    "Codigo_Municipio",
    "Nome_Municipio",
    "PIB",
    "PIB_per_capita"
]

print("\nCampos principais vazios:")
for coluna in campos_principais:
    vazios = (df[coluna].str.strip() == "").sum()
    print(f"{coluna}: {vazios}")

# 4. Verificar campos econômicos por ano
campos_economicos = [
    "VA_Agropecuaria",
    "VA_Industria",
    "VA_Servicos_exceto_APU",
    "VA_APU",
    "VA_Total",
    "Impostos"
]

print("\nCampos econômicos vazios por ano:")
for ano in ["2021", "2022", "2023"]:
    print(f"\nAno: {ano}")

    dados_ano = df[df["Ano"] == ano]

    for coluna in campos_economicos:
        vazios = (dados_ano[coluna].str.strip() == "").sum()
        print(f"{coluna}: {vazios}")

# =====================================================
# AUDITORIA DE VALORES AUSENTES
# =====================================================

print("\n" + "=" * 50)
print("AUDITORIA DE VALORES AUSENTES POR COLUNA")
print("=" * 50)

# Contar campos vazios em cada coluna
auditoria = pd.DataFrame({
    "Coluna": df.columns,
    "Valores_Vazios": [
        (df[col].str.strip() == "").sum()
        for col in df.columns
    ]
})

# Calcular percentual de valores vazios
auditoria["Percentual_Vazio"] = (
    auditoria["Valores_Vazios"] / len(df) * 100
).round(2)

# Mostrar somente colunas que possuem valores vazios
auditoria = auditoria[
    auditoria["Valores_Vazios"] > 0
].sort_values(
    by="Valores_Vazios",
    ascending=False
)

print(auditoria.to_string(index=False))

print("\nTotal de colunas com valores vazios:")
print(len(auditoria))

# =====================================================
# INSPEÇÃO DOS CAMPOS ECONÔMICOS
# =====================================================

campos_numericos = [
    "VA_Agropecuaria",
    "VA_Industria",
    "VA_Servicos_exceto_APU",
    "VA_APU",
    "VA_Total",
    "Impostos",
    "PIB",
    "PIB_per_capita"
]

print("\nINSPEÇÃO DOS CAMPOS ECONÔMICOS")

for coluna in campos_numericos:

    valores = df[coluna].str.strip()
    valores_validos = valores[valores != ""]

    convertidos = pd.to_numeric(
        valores_validos,
        errors="coerce"
    )

    invalidos = convertidos.isna().sum()

    print(f"\n{coluna}")
    print(f"Valores preenchidos: {len(valores_validos)}")
    print(f"Valores inválidos: {invalidos}")
    print(f"Menor valor: {convertidos.min()}")
    print(f"Maior valor: {convertidos.max()}")

# =====================================================
# INVESTIGAÇÃO DE VALORES NEGATIVOS
# =====================================================

print("\n" + "=" * 50)
print("INVESTIGAÇÃO DE VALORES NEGATIVOS")
print("=" * 50)

campos_negativos = [
    "VA_Agropecuaria",
    "VA_Industria",
    "VA_Servicos_exceto_APU",
    "VA_APU",
    "VA_Total",
    "Impostos",
    "PIB",
    "PIB_per_capita"
]

# Criar cópia temporária para análise
df_analise = df.copy()

for coluna in campos_negativos:
    df_analise[coluna] = pd.to_numeric(
        df_analise[coluna].replace("", pd.NA),
        errors="coerce"
    )

# Quantidade de negativos por campo
for coluna in campos_negativos:

    negativos = df_analise[df_analise[coluna] < 0]

    print(f"\n{coluna}: {len(negativos)} registros negativos")

    if not negativos.empty:
        print("Distribuição por ano:")
        print(negativos.groupby("Ano").size().to_string())

# Exemplos de registros com PIB negativo
print("\n" + "=" * 50)
print("EXEMPLOS DE PIB NEGATIVO")
print("=" * 50)

exemplos = df_analise[
    df_analise["PIB"] < 0
][[
    "Ano",
    "Codigo_Municipio",
    "Nome_Municipio",
    "Sigla_UF",
    "VA_Total",
    "Impostos",
    "PIB",
    "PIB_per_capita"
]]

print(exemplos.head(10).to_string(index=False))

# =====================================================
# CONFERÊNCIA DA COMPOSIÇÃO DO PIB
# =====================================================

df_analise["PIB_Calculado"] = (
    df_analise["VA_Total"] + df_analise["Impostos"]
)

df_analise["Diferenca_PIB"] = (
    df_analise["PIB"] - df_analise["PIB_Calculado"]
)

# Desconsiderar registros sem valores setoriais
comparacao = df_analise.dropna(
    subset=["VA_Total", "Impostos", "PIB"]
)

# Tolerância para diferenças de arredondamento
inconsistentes = comparacao[
    comparacao["Diferenca_PIB"].abs() > 0.01
]

print("\nCONFERÊNCIA DA COMPOSIÇÃO DO PIB")
print(f"Registros avaliados: {len(comparacao)}")
print(f"Registros com diferença acima de 0,01: {len(inconsistentes)}")

print("\nMaiores diferenças:")
print(
    comparacao.reindex(
        comparacao["Diferenca_PIB"].abs()
        .sort_values(ascending=False).index
    )[[
        "Ano",
        "Nome_Municipio",
        "VA_Total",
        "Impostos",
        "PIB",
        "Diferenca_PIB"
    ]].head(10).to_string(index=False)
)

# =====================================================
# ETAPA 2.9 - PREPARAÇÃO DEFINITIVA DOS DADOS
# =====================================================

print("\nINICIANDO PREPARAÇÃO DOS DADOS...")

# Criar cópia para preservar a base original
df_preparado = df.copy()

# 1. Padronizar campos textuais
for coluna in df_preparado.select_dtypes(include=["object", "str", "string"]).columns:
    df_preparado[coluna] = (
        df_preparado[coluna].str.strip()
    )

# 2. Converter campos numéricos
campos_numericos = [
    "Ano",
    "VA_Agropecuaria",
    "VA_Industria",
    "VA_Servicos_exceto_APU",
    "VA_APU",
    "VA_Total",
    "Impostos",
    "PIB",
    "PIB_per_capita"
]

for coluna in campos_numericos:
    df_preparado[coluna] = pd.to_numeric(
        df_preparado[coluna].replace("", pd.NA),
        errors="raise"
    )

# 3. Preservar códigos como texto
campos_codigos = [
    "Codigo_Grande_Regiao",
    "Codigo_UF",
    "Codigo_Municipio",
    "Codigo_Mesorregiao",
    "Codigo_Microrregiao",
    "Codigo_Regiao_Geografica_Imediata",
    "Codigo_Regiao_Geografica_Intermediaria",
    "Codigo_Concentracao_Urbana",
    "Codigo_Arranjo_Populacional",
    "Codigo_Regiao_Rural"
]

for coluna in campos_codigos:
    df_preparado[coluna] = df_preparado[coluna].astype("string")

# 4. Criar coluna PIB em milhões de reais
df_preparado["PIB_milhoes"] = (
    df_preparado["PIB"] / 1000
)

# 5. Criar coluna Década
df_preparado["Decada"] = (
    (df_preparado["Ano"] // 10) * 10
)

# 6. Criar data de referência anual
df_preparado["Data_Referencia"] = pd.to_datetime(
    df_preparado["Ano"].astype("Int64").astype("string") + "-01-01"
)

# 7. Conferência
print("\nPREPARAÇÃO CONCLUÍDA!")

print(f"Linhas: {df_preparado.shape[0]}")
print(f"Colunas: {df_preparado.shape[1]}")

print("\nTIPOS DE DADOS:")
print(df_preparado.dtypes.to_string())

print("\nNOVAS COLUNAS:")
print(
    df_preparado[
        ["Ano", "PIB", "PIB_milhoes", "Decada", "Data_Referencia"]
    ].head(5).to_string(index=False)
)

print("\nVALORES NEGATIVOS PRESERVADOS:")
print(
    (df_preparado[campos_numericos] < 0)
    .sum()
    .to_string()
)

# =====================================================
# CRIAÇÃO DA TABELA FATO_ECONOMIA
# =====================================================

colunas_fato = [
    "Ano",
    "Codigo_Municipio",
    "VA_Agropecuaria",
    "VA_Industria",
    "VA_Servicos_exceto_APU",
    "VA_APU",
    "VA_Total",
    "Impostos",
    "PIB",
    "PIB_per_capita",
    "PIB_milhoes",
    "Atividade_Maior_VA",
    "Atividade_Segundo_Maior_VA",
    "Atividade_Terceiro_Maior_VA"
]

df_fato_economia = df_preparado[colunas_fato].copy()

print("\nTABELA FATO_ECONOMIA")
print("Dimensões:", df_fato_economia.shape)

print("\nPrimeiros registros:")
print(df_fato_economia.head().to_string(index=False))

print("\nRegistros duplicados:")
print(df_fato_economia.duplicated(
    subset=["Ano", "Codigo_Municipio"]
).sum())

# =====================================================
# CRIAÇÃO DA DIMENSÃO MUNICÍPIO
# =====================================================

colunas_municipio = [
    "Codigo_Municipio",
    "Nome_Municipio",
    "Codigo_UF",
    "Sigla_UF",
    "Nome_UF",
    "Codigo_Grande_Regiao",
    "Nome_Grande_Regiao",
    "Codigo_Mesorregiao",
    "Nome_Mesorregiao",
    "Codigo_Microrregiao",
    "Nome_Microrregiao",
    "Codigo_Regiao_Geografica_Imediata",
    "Nome_Regiao_Geografica_Imediata",
    "Codigo_Regiao_Geografica_Intermediaria",
    "Nome_Regiao_Geografica_Intermediaria",
    "Amazonia_Legal",
    "Semiarido",
    "Hierarquia_Urbana",
    "Hierarquia_Urbana_Principais_Categorias",
    "Codigo_Regiao_Rural",
    "Nome_Regiao_Rural"
]

# Utilizar 2023 como referência geográfica
df_dim_municipio = (
    df_preparado[df_preparado["Ano"] == 2023]
    [colunas_municipio]
    .drop_duplicates(subset=["Codigo_Municipio"])
    .copy()
)

# Ordenar pelo código municipal
df_dim_municipio = df_dim_municipio.sort_values(
    "Codigo_Municipio"
).reset_index(drop=True)

# Conferências
print("\nDIMENSÃO MUNICIPIO")
print("Dimensões:", df_dim_municipio.shape)

print("\nPrimeiros registros:")
print(df_dim_municipio.head().to_string(index=False))

print("\nCódigos municipais duplicados:")
print(df_dim_municipio["Codigo_Municipio"].duplicated().sum())

print("\nMunicípios distintos:")
print(df_dim_municipio["Codigo_Municipio"].nunique())

# =====================================================
# CRIAÇÃO DA DIMENSÃO ANO
# =====================================================

colunas_ano = [
    "Ano",
    "Data_Referencia",
    "Decada"
]

df_dim_ano = (
    df_preparado[colunas_ano]
    .drop_duplicates(subset=["Ano"])
    .sort_values("Ano")
    .reset_index(drop=True)
    .copy()
)

# Conferências
print("\nDIMENSÃO ANO")
print("Dimensões:", df_dim_ano.shape)

print("\nRegistros:")
print(df_dim_ano.to_string(index=False))

print("\nAnos duplicados:")
print(df_dim_ano["Ano"].duplicated().sum())

print("\nQuantidade de anos:")
print(df_dim_ano["Ano"].nunique())

# =====================================================
# VALIDAÇÃO DOS RELACIONAMENTOS
# =====================================================

print("\n" + "=" * 50)
print("VALIDAÇÃO DOS RELACIONAMENTOS")
print("=" * 50)

# 1. Verificar municípios sem correspondência
municipios_fato = set(df_fato_economia["Codigo_Municipio"])
municipios_dim = set(df_dim_municipio["Codigo_Municipio"])

municipios_sem_correspondencia = (
    municipios_fato - municipios_dim
)

print("\nMunicípios sem correspondência:")
print(len(municipios_sem_correspondencia))

# 2. Verificar anos sem correspondência
anos_fato = set(df_fato_economia["Ano"])
anos_dim = set(df_dim_ano["Ano"])

anos_sem_correspondencia = anos_fato - anos_dim

print("\nAnos sem correspondência:")
print(len(anos_sem_correspondencia))

# 3. Testar junção das três tabelas
df_teste = (
    df_fato_economia
    .merge(
        df_dim_municipio,
        on="Codigo_Municipio",
        how="left",
        validate="many_to_one"
    )
    .merge(
        df_dim_ano,
        on="Ano",
        how="left",
        validate="many_to_one",
        suffixes=("", "_dim")
    )
)

print("\nRESULTADO DA JUNÇÃO:")
print("Linhas antes:", len(df_fato_economia))
print("Linhas depois:", len(df_teste))

print("\nValores sem município:")
print(df_teste["Nome_Municipio"].isna().sum())

print("\nValores sem ano:")
print(df_teste["Data_Referencia"].isna().sum())

# =====================================================
# EXPORTAÇÃO DAS TABELAS EM CSV
# =====================================================

from pathlib import Path

# Diretório do projeto
pasta_saida = Path(__file__).parent

# Exportar FATO_ECONOMIA
df_fato_economia.to_csv(
    pasta_saida / "fato_economia.csv",
    index=False,
    encoding="utf-8-sig"
)

# Exportar DIM_MUNICIPIO
df_dim_municipio.to_csv(
    pasta_saida / "dim_municipio.csv",
    index=False,
    encoding="utf-8-sig"
)

# Exportar DIM_ANO
df_dim_ano.to_csv(
    pasta_saida / "dim_ano.csv",
    index=False,
    encoding="utf-8-sig"
)

# Conferir arquivos exportados
print("\n" + "=" * 50)
print("EXPORTAÇÃO CONCLUÍDA")
print("=" * 50)

for arquivo in [
    "fato_economia.csv",
    "dim_municipio.csv",
    "dim_ano.csv"
]:
    caminho = pasta_saida / arquivo

    print(f"\nArquivo: {arquivo}")
    print(f"Existe: {caminho.exists()}")
    print(f"Tamanho: {caminho.stat().st_size / (1024 * 1024):.2f} MB")

    # =====================================================
    # VALIDAÇÃO DOS CSVs EXPORTADOS
    # =====================================================

    fato_teste = pd.read_csv(
        pasta_saida / "fato_economia.csv",
        dtype={"Codigo_Municipio": "string"}
    )

    municipio_teste = pd.read_csv(
        pasta_saida / "dim_municipio.csv",
        dtype={"Codigo_Municipio": "string"}
    )

    ano_teste = pd.read_csv(
        pasta_saida / "dim_ano.csv"
    )

    print("\nVALIDAÇÃO DOS CSVs")
    print("Fato:", fato_teste.shape)
    print("Municípios:", municipio_teste.shape)
    print("Anos:", ano_teste.shape)

    # =====================================================
    # DATAFRAME PARA ANÁLISE EXPLORATÓRIA (EDA)
    # =====================================================

    df_eda = pd.read_csv(
        pasta_saida / "fato_economia.csv",
        dtype={"Codigo_Municipio": "string"}
    )

    print("\nDATAFRAME PARA EDA")
    print("Dimensões:", df_eda.shape)
    print(df_eda.head())

# =====================================================
# INCLUIR INFORMAÇÕES DO MUNICÍPIO NO DATAFRAME DE EDA
# =====================================================

df_eda = df_eda.merge(
    df_dim_municipio[
        [
            "Codigo_Municipio",
            "Nome_Municipio",
            "Nome_Grande_Regiao"
        ]
    ],
    on="Codigo_Municipio",
    how="left",
    validate="many_to_one"
)

print("\nVALIDAÇÃO DAS INFORMAÇÕES MUNICIPAIS")
print("Dimensões:", df_eda.shape)
print("Municípios sem identificação:", df_eda["Nome_Municipio"].isna().sum())

# =====================================================
# EDA 01 - EVOLUÇÃO DO PIB BRASILEIRO
# =====================================================

df_pib_anual = (
    df_eda.groupby("Ano")["PIB"]
    .sum()
    .reset_index()
)

df_pib_anual["PIB_bilhoes"] = df_pib_anual["PIB"] / 1_000_000

print("\nEVOLUÇÃO DO PIB BRASILEIRO")
print(df_pib_anual[["Ano", "PIB_bilhoes"]].to_string(index=False))

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.plot(
    df_pib_anual["Ano"],
    df_pib_anual["PIB_bilhoes"],
    marker="o"
)

plt.title("Evolução do PIB dos Municípios Brasileiros (2010–2023)")
plt.xlabel("Ano")
plt.ylabel("PIB (R$ bilhões)")
plt.xticks(df_pib_anual["Ano"], rotation=45)
plt.grid(True)
plt.tight_layout()

plt.show()

# =====================================================
# EDA 02 - PIB POR GRANDE REGIÃO
# =====================================================

df_pib_regiao = (
    df_eda.groupby(
        ["Ano", "Nome_Grande_Regiao"]
    )["PIB"]
    .sum()
    .reset_index()
)

df_pib_regiao["PIB_bilhoes"] = (
    df_pib_regiao["PIB"] / 1_000_000
)

print("\nPIB POR GRANDE REGIÃO")
print(
    df_pib_regiao[
        ["Ano", "Nome_Grande_Regiao", "PIB_bilhoes"]
    ].to_string(index=False)
)

# =====================================================
# GRÁFICO EDA 02 - EVOLUÇÃO DO PIB POR REGIÃO
# =====================================================

plt.figure(figsize=(12, 6))

for regiao in df_pib_regiao["Nome_Grande_Regiao"].unique():

    dados = df_pib_regiao[
        df_pib_regiao["Nome_Grande_Regiao"] == regiao
    ]

    plt.plot(
        dados["Ano"],
        dados["PIB_bilhoes"],
        marker="o",
        label=regiao
    )

plt.title("Evolução do PIB por Grande Região (2010–2023)")
plt.xlabel("Ano")
plt.ylabel("PIB (R$ bilhões)")
plt.xticks(df_pib_regiao["Ano"].unique(), rotation=45)
plt.legend(title="Grande Região")
plt.grid(True)
plt.tight_layout()

plt.show()

# =====================================================
# EDA 03 - CRESCIMENTO PERCENTUAL DO PIB POR REGIÃO
# =====================================================

# Separar os valores de 2010 e 2023
df_crescimento = df_pib_regiao[
    df_pib_regiao["Ano"].isin([2010, 2023])
].copy()

# Organizar os anos em colunas
df_crescimento = df_crescimento.pivot(
    index="Nome_Grande_Regiao",
    columns="Ano",
    values="PIB_bilhoes"
).reset_index()

# Calcular crescimento percentual acumulado
df_crescimento["Crescimento_percentual"] = (
    (df_crescimento[2023] - df_crescimento[2010])
    / df_crescimento[2010]
) * 100

# Ordenar do maior para o menor crescimento
df_crescimento = df_crescimento.sort_values(
    "Crescimento_percentual",
    ascending=False
)

print("\nCRESCIMENTO PERCENTUAL DO PIB POR REGIÃO (2010-2023)")
print(
    df_crescimento[
        ["Nome_Grande_Regiao", 2010, 2023, "Crescimento_percentual"]
    ].to_string(index=False)
)
# =====================================================
# GRÁFICO EDA 03 - CRESCIMENTO PERCENTUAL POR REGIÃO
# =====================================================

plt.figure(figsize=(10, 6))

plt.barh(
    df_crescimento["Nome_Grande_Regiao"],
    df_crescimento["Crescimento_percentual"]
)

plt.title("Crescimento Percentual do PIB por Região (2010–2023)")
plt.xlabel("Crescimento acumulado (%)")
plt.ylabel("Grande Região")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.show()

# =====================================================
# EDA 04 - TOP 10 MUNICÍPIOS COM MAIOR PIB EM 2023
# =====================================================

df_top10_pib = (
    df_eda[df_eda["Ano"] == 2023]
    .nlargest(10, "PIB")
    [["Nome_Municipio", "PIB", "PIB_per_capita", "Nome_Grande_Regiao"]]
    .copy()
)

df_top10_pib["PIB_bilhoes"] = df_top10_pib["PIB"] / 1_000_000

print("\nTOP 10 MUNICÍPIOS COM MAIOR PIB EM 2023")
print(
    df_top10_pib[
        ["Nome_Municipio", "Nome_Grande_Regiao", "PIB_bilhoes", "PIB_per_capita"]
    ].to_string(index=False)
)

# =====================================================
# GRÁFICO EDA 04 - TOP 10 MUNICÍPIOS POR PIB
# =====================================================

plt.figure(figsize=(11, 6))

plt.barh(
    df_top10_pib["Nome_Municipio"],
    df_top10_pib["PIB_bilhoes"]
)

plt.title("Top 10 Municípios com Maior PIB em 2023")
plt.xlabel("PIB (R$ bilhões)")
plt.ylabel("Município")
plt.gca().invert_yaxis()
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.show()

# =====================================================
# EDA 05 - PARTICIPAÇÃO DOS 10 MAIORES MUNICÍPIOS NO PIB
# =====================================================

# PIB total do Brasil em 2023
pib_total_brasil = df_eda.loc[
    df_eda["Ano"] == 2023, "PIB"
].sum()

# PIB somado dos 10 maiores municípios
pib_top10 = df_top10_pib["PIB"].sum()

# Participação percentual
participacao_top10 = (pib_top10 / pib_total_brasil) * 100

print("\nCONCENTRAÇÃO DO PIB NOS 10 MAIORES MUNICÍPIOS")
print(f"PIB total do Brasil: R$ {pib_total_brasil / 1_000_000:.2f} bilhões")
print(f"PIB dos 10 municípios: R$ {pib_top10 / 1_000_000:.2f} bilhões")
print(f"Participação no PIB nacional: {participacao_top10:.2f}%")

# =====================================================
# EDA 06 - TOP 10 MUNICÍPIOS POR PIB PER CAPITA
# =====================================================

df_top10_per_capita = (
    df_eda[df_eda["Ano"] == 2023]
    .nlargest(10, "PIB_per_capita")
    [[
        "Nome_Municipio",
        "Nome_Grande_Regiao",
        "PIB",
        "PIB_per_capita"
    ]]
    .copy()
)

print("\nTOP 10 MUNICÍPIOS POR PIB PER CAPITA EM 2023")

print(
    df_top10_per_capita[
        [
            "Nome_Municipio",
            "Nome_Grande_Regiao",
            "PIB_per_capita"
        ]
    ].to_string(index=False)
)

# =====================================================
# GRÁFICO EDA 06 - TOP 10 PIB PER CAPITA
# =====================================================

plt.figure(figsize=(11, 6))

plt.barh(
    df_top10_per_capita["Nome_Municipio"],
    df_top10_per_capita["PIB_per_capita"]
)

plt.title("Top 10 Municípios por PIB per Capita (2023)")
plt.xlabel("PIB per capita (R$)")
plt.ylabel("Município")
plt.gca().invert_yaxis()
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.show()


# =====================================================
# EDA 1 - EVOLUÇÃO DO PIB BRASILEIRO (2010-2023)
# =====================================================

# Somar o PIB de todos os municípios por ano
pib_anual = (
    df_fato_economia
    .groupby("Ano", as_index=False)["PIB_milhoes"]
    .sum()
    .sort_values("Ano")
)

# Calcular crescimento percentual em relação ao ano anterior
pib_anual["Crescimento_%"] = (
    pib_anual["PIB_milhoes"].pct_change() * 100
)

# Calcular crescimento acumulado entre 2010 e 2023
pib_2010 = pib_anual.loc[
    pib_anual["Ano"] == 2010, "PIB_milhoes"
].iloc[0]

pib_2023 = pib_anual.loc[
    pib_anual["Ano"] == 2023, "PIB_milhoes"
].iloc[0]

crescimento_acumulado = (
    (pib_2023 / pib_2010) - 1
) * 100

print("\nEDA 1 - EVOLUÇÃO DO PIB BRASILEIRO")
print(pib_anual.round(2).to_string(index=False))

print(f"\nPIB em 2010: R$ {pib_2010:,.2f} milhões")
print(f"PIB em 2023: R$ {pib_2023:,.2f} milhões")
print(f"Crescimento acumulado: {crescimento_acumulado:.2f}%")


# =====================================================
# EDA 2 - PARTICIPAÇÃO DAS REGIÕES NO PIB (2023)
# =====================================================

# Filtrar os dados de 2023
df_pib_regioes_2023 = df_eda[
    df_eda["Ano"] == 2023
].copy()

# Somar o PIB por Grande Região
df_participacao_regiao = (
    df_pib_regioes_2023
    .groupby("Nome_Grande_Regiao", as_index=False)["PIB"]
    .sum()
)

# Calcular participação percentual
pib_total = df_participacao_regiao["PIB"].sum()

df_participacao_regiao["Participacao_%"] = (
    df_participacao_regiao["PIB"] / pib_total
) * 100

# Converter PIB para bilhões de reais
df_participacao_regiao["PIB_bilhoes"] = (
    df_participacao_regiao["PIB"] / 1_000_000
)

# Ordenar da maior para a menor participação
df_participacao_regiao = df_participacao_regiao.sort_values(
    "Participacao_%",
    ascending=False
)

print("\nEDA 2 - PARTICIPAÇÃO DAS REGIÕES NO PIB BRASILEIRO (2023)")

print(
    df_participacao_regiao[
        ["Nome_Grande_Regiao", "PIB_bilhoes", "Participacao_%"]
    ].round(2).to_string(index=False)
)

print(f"\nPIB nacional: R$ {pib_total / 1_000_000:.2f} bilhões")
print(
    f"Total das participações: "
    f"{df_participacao_regiao['Participacao_%'].sum():.2f}%"
)


# =====================================================
# EDA 3 - COMPOSIÇÃO SETORIAL DA ECONOMIA (2021)
# =====================================================

import matplotlib.pyplot as plt

# Filtrar os dados de 2021
df_setores_2021 = df_fato_economia[
    df_fato_economia["Ano"] == 2021
].copy()

# Definir os setores econômicos
colunas_setores = {
    "VA_Agropecuaria": "Agropecuária",
    "VA_Industria": "Indústria",
    "VA_Servicos_exceto_APU": "Serviços",
    "VA_APU": "Administração Pública"
}

# Somar o valor adicionado de cada setor
df_composicao_setorial = pd.DataFrame({
    "Setor": list(colunas_setores.values()),
    "VA": [
        df_setores_2021[coluna].sum()
        for coluna in colunas_setores.keys()
    ]
})

# Calcular participação percentual
va_total = df_composicao_setorial["VA"].sum()

df_composicao_setorial["Participacao_%"] = (
    df_composicao_setorial["VA"] / va_total
) * 100

# Converter para bilhões de reais
df_composicao_setorial["VA_bilhoes"] = (
    df_composicao_setorial["VA"] / 1_000_000
)

# Ordenar da maior para a menor participação
df_composicao_setorial = df_composicao_setorial.sort_values(
    "Participacao_%",
    ascending=False
)

print("\nEDA 3 - COMPOSIÇÃO SETORIAL DA ECONOMIA (2021)")

print(
    df_composicao_setorial[
        ["Setor", "VA_bilhoes", "Participacao_%"]
    ].round(2).to_string(index=False)
)

print(f"\nValor Adicionado total: R$ {va_total / 1_000_000:.2f} bilhões")
print(
    f"Total das participações: "
    f"{df_composicao_setorial['Participacao_%'].sum():.2f}%"
)

# Gráfico de composição setorial
plt.figure(figsize=(10, 6))

plt.barh(
    df_composicao_setorial["Setor"],
    df_composicao_setorial["Participacao_%"]
)

plt.xlabel("Participação (%)")
plt.ylabel("Setor econômico")
plt.title("Composição setorial do Valor Adicionado - Brasil (2021)")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()


# =====================================================
# EDA 4 - TOP 10 MUNICÍPIOS POR PIB (2023)
# =====================================================

# Filtrar os dados de 2023
df_top_municipios = df_eda[
    df_eda["Ano"] == 2023
].copy()

# Agrupar e somar o PIB por município
df_top_municipios = (
    df_top_municipios[
        ["Nome_Municipio", "Nome_Grande_Regiao", "PIB", "PIB_per_capita"]
    ]
    .sort_values("PIB", ascending=False)
    .head(10)
    .copy()
)

# Converter PIB para bilhões de reais
df_top_municipios["PIB_bilhoes"] = (
    df_top_municipios["PIB"] / 1_000_000
)

print("\nEDA 4 - TOP 10 MUNICÍPIOS POR PIB (2023)")

print(
    df_top_municipios[
        [
            "Nome_Municipio",
            "Nome_Grande_Regiao",
            "PIB_bilhoes",
            "PIB_per_capita"
        ]
    ].round(2).to_string(index=False)
)

# Participação dos 10 municípios no PIB nacional
pib_nacional = df_eda.loc[
    df_eda["Ano"] == 2023, "PIB"
].sum()

pib_top10 = df_top_municipios["PIB"].sum()

participacao_top10 = (pib_top10 / pib_nacional) * 100

print(f"\nPIB dos 10 municípios: R$ {pib_top10 / 1_000_000:.2f} bilhões")
print(f"PIB nacional: R$ {pib_nacional / 1_000_000:.2f} bilhões")
print(f"Participação dos 10 municípios: {participacao_top10:.2f}%")

# Gráfico
import matplotlib.pyplot as plt

df_grafico = df_top_municipios.sort_values("PIB_bilhoes")

plt.figure(figsize=(10, 6))
plt.barh(
    df_grafico["Nome_Municipio"],
    df_grafico["PIB_bilhoes"]
)

plt.xlabel("PIB (R$ bilhões)")
plt.ylabel("Município")
plt.title("10 municípios com maior PIB - Brasil (2023)")
plt.tight_layout()
plt.show()



# =====================================================
# EDA 5 - TOP 10 MUNICÍPIOS POR PIB PER CAPITA (2023)
# =====================================================

# Filtrar os dados de 2023
df_pib_per_capita = df_eda[
    df_eda["Ano"] == 2023
].copy()

# Selecionar os 10 municípios com maior PIB per capita
df_top_per_capita = (
    df_pib_per_capita[
        [
            "Nome_Municipio",
            "Nome_Grande_Regiao",
            "PIB",
            "PIB_per_capita"
        ]
    ]
    .sort_values("PIB_per_capita", ascending=False)
    .head(10)
    .copy()
)

# Converter PIB total para bilhões de reais
df_top_per_capita["PIB_bilhoes"] = (
    df_top_per_capita["PIB"] / 1_000_000
)

print("\nEDA 5 - TOP 10 MUNICÍPIOS POR PIB PER CAPITA (2023)")

print(
    df_top_per_capita[
        [
            "Nome_Municipio",
            "Nome_Grande_Regiao",
            "PIB_per_capita",
            "PIB_bilhoes"
        ]
    ].round(2).to_string(index=False)
)

# Estatísticas descritivas do PIB per capita
print("\nESTATÍSTICAS DO PIB PER CAPITA (2023)")

print(
    df_pib_per_capita["PIB_per_capita"]
    .describe()
    .round(2)
)

# Gráfico
import matplotlib.pyplot as plt

df_grafico_per_capita = df_top_per_capita.sort_values(
    "PIB_per_capita"
)

plt.figure(figsize=(10, 6))

plt.barh(
    df_grafico_per_capita["Nome_Municipio"],
    df_grafico_per_capita["PIB_per_capita"]
)

plt.xlabel("PIB per capita (R$)")
plt.ylabel("Município")
plt.title("10 municípios com maior PIB per capita - Brasil (2023)")
plt.tight_layout()
plt.show()


# =====================================================
# RELATÓRIO FINAL DO PROJETO - EBAC
# =====================================================

from pathlib import Path

pasta_projeto = Path(
    r"C:\Users\carlo\Desktop\Analise de Dados\Projeto Final"
)

conteudo_relatorio = r"""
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

Instituto Brasileiro de Geografia e Estatística (IBGE).
PIB dos Municípios — base de dados 2010–2023.
"""

arquivo_relatorio = pasta_projeto / "relatorio_projeto.md"

arquivo_relatorio.write_text(
    conteudo_relatorio,
    encoding="utf-8"
)

print("\nRelatório criado com sucesso!")
print(f"Arquivo: {arquivo_relatorio}")
print(f"Tamanho: {arquivo_relatorio.stat().st_size / 1024:.2f} KB")


# =====================================================
# README DO PROJETO - GITHUB
# =====================================================

conteudo_readme = """
# Análise do PIB dos Municípios Brasileiros (2010–2023)

## Sobre o projeto

Projeto desenvolvido como trabalho final do curso de Analista de Dados da EBAC.

O objetivo é analisar a evolução do Produto Interno Bruto (PIB) dos municípios
brasileiros entre 2010 e 2023, identificando tendências econômicas,
diferenças regionais, concentração municipal e composição setorial.

## Fonte dos dados

- **Instituição:** Instituto Brasileiro de Geografia e Estatística (IBGE)
- **Base:** PIB dos Municípios — base de dados 2010–2023
- **Abrangência:** Brasil
- **Período:** 2010 a 2023

## Tecnologias utilizadas

- Python
- Pandas
- Matplotlib
- Looker Studio
- Git e GitHub

## Estrutura do projeto

| Arquivo | Descrição |
|---|---|
| `01_inspecao_base.py` | Inspeção, preparação, análises e geração dos relatórios |
| `fato_economia.csv` | Tabela com indicadores econômicos municipais |
| `dim_municipio.csv` | Dimensão com informações geográficas dos municípios |
| `dim_ano.csv` | Dimensão temporal |
| `relatorio_projeto.md` | Relatório com metodologia, resultados e insights |
| `README.md` | Apresentação do projeto |

## Análises realizadas

1. Evolução do PIB brasileiro entre 2010 e 2023.
2. Participação das grandes regiões no PIB nacional em 2023.
3. Composição setorial da economia brasileira em 2021.
4. Ranking dos dez municípios com maior PIB em 2023.
5. Ranking dos dez municípios com maior PIB per capita em 2023.

## Principais resultados

- O PIB nominal brasileiro passou de R$ 3,89 trilhões em 2010 para
  R$ 10,94 trilhões em 2023.
- A Região Sudeste concentrou 53% do PIB nacional em 2023.
- O setor de Serviços representou 50,69% do Valor Adicionado em 2021.
- Os dez municípios com maior PIB concentraram 24,53% do PIB nacional em 2023.
- Saquarema (RJ) apresentou o maior PIB per capita em 2023.

## Dashboard

**Looker Studio:** [Adicionar link do dashboard]

## Relatório completo

Consulte o arquivo `relatorio_projeto.md` neste repositório.

## Autor

Projeto desenvolvido para conclusão do curso de Analista de Dados da EBAC.

"""

arquivo_readme = pasta_projeto / "README.md"

arquivo_readme.write_text(
    conteudo_readme,
    encoding="utf-8"
)

print("\nREADME criado com sucesso!")
print(f"Arquivo: {arquivo_readme}")
