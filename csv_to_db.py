import pandas as pd
import sqlite3
import os
import glob
import re
import unicodedata


def limpar_nome_tabela(nome_arquivo):
    """
    Transforma o nome do arquivo em um nome seguro para tabela SQL.
    Exemplo:
    'Censo 2022 - População por religião.csv'
    vira:
    'censo_2022_populacao_por_religiao'
    """

    nome = os.path.splitext(os.path.basename(nome_arquivo))[0]

    # Remove acentos
    nome = unicodedata.normalize("NFKD", nome)
    nome = "".join(c for c in nome if not unicodedata.combining(c))

    # Minúsculo
    nome = nome.lower()

    # Troca tudo que não for letra/número por _
    nome = re.sub(r"[^a-z0-9]+", "_", nome)

    # Remove _ sobrando
    nome = nome.strip("_")

    return nome


def ler_csv_com_tentativas(caminho_csv):
    """
    Tenta ler CSV com separadores e encodings comuns no Brasil.
    """

    tentativas = [
        {"sep": ";", "encoding": "utf-8"},
        {"sep": ";", "encoding": "latin1"},
        {"sep": ",", "encoding": "utf-8"},
        {"sep": ",", "encoding": "latin1"},
    ]

    for config in tentativas:
        try:
            df = pd.read_csv(caminho_csv, **config)
            return df
        except Exception:
            pass

    raise Exception(f"Não consegui ler o arquivo: {caminho_csv}")


pasta_csvs = r"C:\Users\Vinícius Andrade\Downloads\censo"
db_saida = "ibge_censo_2022.db"

arquivos_csv = glob.glob(os.path.join(pasta_csvs, "*.csv"))

if not arquivos_csv:
    print("Nenhum arquivo CSV encontrado na pasta.")
    exit()

conn = sqlite3.connect(db_saida)

for arquivo in arquivos_csv:
    print(f"Lendo: {arquivo}")

    nome_tabela = limpar_nome_tabela(arquivo)
    df = ler_csv_com_tentativas(arquivo)

    # Remove colunas totalmente vazias
    df = df.dropna(axis=1, how="all")

    # Salva no banco
    df.to_sql(nome_tabela, conn, if_exists="replace", index=False)

    print(f"Tabela criada: {nome_tabela} | Linhas: {len(df)} | Colunas: {len(df.columns)}")

conn.close()

print(f"\nBanco criado com sucesso: {db_saida}")