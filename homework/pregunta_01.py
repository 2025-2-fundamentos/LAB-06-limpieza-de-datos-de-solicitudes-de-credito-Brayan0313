"""
Escriba el codigo que ejecute la accion solicitada en la pregunta.
"""


"""
Escriba el codigo que ejecute la accion solicitada en la pregunta.
"""

"""
Escriba el codigo que ejecute la accion solicitada en la pregunta.
"""

"""
Escriba el codigo que ejecute la accion solicitada en la pregunta.
"""

import pandas as pd
import os

def pregunta_01():
    """
    Realice la limpieza del archivo "files/input/solicitudes_de_credito.csv".
    El archivo limpio debe escribirse exactamente en:
    "files/output/solicitudes_de_credito.csv"
    """
    input_file = "files/input/solicitudes_de_credito.csv"
    output_file = "files/output/solicitudes_de_credito.csv"
    main(input_file, output_file)


def load_data(input_file):
    df = pd.read_csv(input_file, sep=";", index_col=0)
    return df


def text_normalization(dataframe, columna):
    dataframe[columna] = (
        dataframe[columna]
        .str.lower()
        .str.strip()
        .str.replace("_", " ")
        .str.replace("-", " ")
        .str.replace(",", "")
        .str.replace(".00", "")
        .str.replace("$", "")
        .str.strip()
    )
    return dataframe


def main(input_file, output_file):

    columnas = [
        "sexo",
        "tipo_de_emprendimiento",
        "idea_negocio",
        "monto_del_credito",
        "línea_credito",
    ]

    df = load_data(input_file)

    # Normalización
    for columna in columnas:
        df = text_normalization(df, columna)

    df["barrio"] = (
        df["barrio"]
        .str.lower()
        .str.replace("_", " ")
        .str.replace("-", " ")
    )

    # Tipos
    df["comuna_ciudadano"] = df["comuna_ciudadano"].astype(int)
    df["monto_del_credito"] = df["monto_del_credito"].astype(float)

    # Fechas en dos posibles formatos
    df["fecha_de_beneficio"] = pd.to_datetime(
        df["fecha_de_beneficio"], format="%d/%m/%Y", errors="coerce"
    ).combine_first(
        pd.to_datetime(df["fecha_de_beneficio"], format="%Y/%m/%d", errors="coerce")
    )

    # Limpiar duplicados y nulos
    df = df.drop_duplicates()
    df = df.dropna()

    # Guardar salida final EXACTA
    save_output(df, output_file)


def save_output(dataframe, output_file):
    directory = os.path.dirname(output_file)
    if not os.path.exists(directory):
        os.makedirs(directory)

    dataframe.to_csv(output_file, sep=";", index=False)


if "__main__" in __name__:
    main(
        input_file="files/input/solicitudes_de_credito.csv",
        output_file="files/output/solicitudes_de_credito.csv",
    )
