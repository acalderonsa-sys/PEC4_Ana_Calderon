"""
Ex5: análisis de la distribución de goles

    Este módulo contiene funciones para:
        - Calcular la distribución de goles marcados por equipos locales y visitantes.
        - Visualizar la frecuencia de goles de cada equipo mediante un gráfico de barras.
"""

import pandas as pd
import matplotlib.pyplot as plt
import config


def goals_distribution(data) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Calcula la distribución de goles marcados por los equipos locales y visitantes.
    Finamente, crea un nuevo dataframe con esta información

    Args:
        data: DataFrame

    Returns:
        tuple[DataFrame, DataFrame]:
            - distr_goals_home: distribución de goles de los equipos locales
            - distr_goals_away: distribución de goles de los equipos visitantes
    """

    distr_goals_home = data.groupby("FTHG").size().reset_index()
    distr_goals_away = data.groupby("FTAG").size().reset_index()

    distr_goals_home.columns = ["Goals", "Matches"]
    distr_goals_away.columns = ["Goals", "Matches"]

    return distr_goals_home, distr_goals_away


def plot_goals_distribution(distr_goals_home, distr_goals_away) -> None:
    """
    Genera un gráfico de barras comparando la distribución de goles entre los
    equipos locales y visitantes.

    Args:
        - distr_goals_home: DataFrame
        - distr_goals_away: DataFrame

    Returns:
            None
    """

    fig, axes = plt.subplots(1, 2, figsize=(8, 5))

    axes[0].bar(distr_goals_home["Goals"], distr_goals_home["Matches"])
    axes[0].set_title("Home Goals")
    axes[0].set_xlabel("Goals")
    axes[0].set_ylabel("Matches")

    axes[1].bar(distr_goals_away["Goals"], distr_goals_away["Matches"])
    axes[1].set_title("Away Goals")
    axes[1].set_xlabel("Goals")
    axes[1].set_ylabel("Matches")

    fig.subplots_adjust(wspace=1)

    # Guardamos la gráfica en la carpeta img
    plt.savefig(f"img/grafica_ex3_{config.NOM_ALUMNE}_{config.DATE_TIME}.png")

    plt.show()
    plt.close()
