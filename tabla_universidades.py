import pandas as pd

df = pd.read_csv(
    "Programas de Universidades_8.csv",
    sep="|",
    encoding="latin-1",
    engine="python"
)

df.columns = df.columns.str.strip()

df_unificado = df[
    [
        "NOMBRE",
        "PERIODO_LICENCIAMIENTO",
        "DEPARTAMENTO_LOCAL",
        "DENOMINACION_PROGRAMA"
    ]
]

print(df_unificado.head())

df_unificado.to_csv(
    "universidades_licenciadas_unificado.csv",
    index=False
)
