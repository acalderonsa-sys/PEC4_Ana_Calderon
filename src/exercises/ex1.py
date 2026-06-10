"""
Ex1 : Carga del dataset y análisis exploratorio de los datos

    Este módulo contiene funciones para:
        - Cargar el dataset de la liga de fútbol, limpiando columnas innecesarias
        - Visualizar la distribución de goles de locales y visitantes mediante boxplots
"""

import pandas as pd
import matplotlib.pyplot as plt
import config

def load_and_eda(file) -> pd.DataFrame:
    """
    Carga un archivo CSV en un DataFrame de pandas, eliminando las columnas
   'HTHG', 'HTAG' y 'HTR'.

    Args:
        file: Ruta al archivo CSV que contiene los datos.

    Returns:
        df: DataFrame
    """

    df = pd.read_csv(file, decimal=",", )

    df = df.drop(columns=["HTHG", "HTAG", "HTR"])
    print(pd.concat([df.head(), df.tail()]))

    return df

def plot_home_away_goals(data) -> None:
    """
     Genera dos diagramas de caja (boxplots) para visualizar la distribución
     de goles marcados por los equipos locales y los equipos visitantes.

     El primer gráfico muestra la distribución de la variable 'FTHG'
     (Full Time Home Goals) y el segundo la de 'FTAG'
     (Full Time Away Goals).

     Args:
         data: DataFrame

     Returns:
         None
     """

    fig, axes = plt.subplots(1, 2, figsize=(8, 5))

    axes[0].boxplot(data["FTHG"])
    axes[0].set_title("Number of goals scored by Home Team")
    axes[0].set_ylabel("Goals")

    axes[1].boxplot(data["FTAG"])
    axes[1].set_title("Number of goals scored by Away Team")
    axes[1].set_ylabel("Goals")

    fig.subplots_adjust(wspace=1)

    # Guardamos la gráfica en la carpeta img
    plt.savefig(f"img/grafica_ex1_{config.NOM_ALUMNE}_{config.DATE_TIME}.png")

    plt.show()
    plt.close()
