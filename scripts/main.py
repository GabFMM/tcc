import pandas as pd
import numpy as np

# Analisa nº de atendimentos para cada faixa horária de 2 em 2 horas
def analisarDataAtendimento(df: pd.DataFrame):
    df["Data do Atendimento"] = pd.to_datetime(
        df["Data do Atendimento"],
        format="%d/%m/%Y %H:%M:%S",
        errors="coerce"
    )

    series = df["Data do Atendimento"].sort_values()

    faixas = pd.cut(
        series.dt.hour,
        bins=range(0, 25, 2),
        right=False,
        labels=[f"{i:.02d}-{i+2:.02d}h" for i in range(0, 25, 2)]
    )

    atendimentos = faixas.value_counts().sort_index()

    print(atendimentos)

# Analisa nº de atendimentos para cada faixa etária de 5 em 5 anos até 80 anos
def analisarDataNascimento(df: pd.DataFrame):
    df["Data do Atendimento"] = pd.to_datetime(
        df["Data do Atendimento"],
        format="%d/%m/%Y %H:%M:%S",
        errors="coerce"
    )

    df["Data de Nascimento"] = pd.to_datetime(
        df["Data de Nascimento"],
        format="%d/%m/%Y %H:%M:%S",
        errors="coerce"
    )

    atendimento = df["Data do Atendimento"]
    nascimento = df["Data de Nascimento"]

    idades = (
        atendimento.dt.year - nascimento.dt.year
        - (
            (atendimento.dt.month < nascimento.dt.month)
            | (
                (atendimento.dt.month == nascimento.dt.month)
                & (atendimento.dt.day < nascimento.dt.day)
            )
        )
    )

    faixas = pd.cut(
        idades,
        bins=[*range(0, 81, 5), np.inf],
        right=False,
        labels=[
            *[f"{i}-{i+5} anos" for i in range(0, 80, 5)],
            "80+ anos"
        ]
    )

    atendimentos = faixas.value_counts().sort_index()

    print(atendimentos)

# Analisa nº de atendimentos por gênero
def analisarSexo(df: pd.DataFrame):
    atendimentos = df["Sexo"].value_counts()

    print(atendimentos)

def analisarDescricaoCID(df: pd.DataFrame):
    print(df["Descrição do CID"].value_counts())

if __name__ == "__main__":
    df = pd.read_csv(
        "data/2026-12-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        sep=";",
        encoding="latin1",
        low_memory=False
    )

    analisarDescricaoCID(df)