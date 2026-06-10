"""
Ex6: Dataframe summary_1995_2025. Podium.

    Este módulo contiene funciones para:
        - Calcular el total de goles en la competición.
        - Calcular el total de goles por equipo (locales, visitantes y totales).
        - Unificar la información obtenida anteriormente.
        - Visualizar el podio histórico de equipos según puntos.
"""

import pandas as pd
import matplotlib.pyplot as plt
import config

def fun_total_goals(data) -> tuple[int, int, int]:
    """
    Calcula el número total de goles de los equipos locales, los visitantes y el total
    de goles en todos los partidos.

    Args:
        pd.DataFram: data

    Returns:
        tuple[int, int, int]:
            - número total de goles de los equipos locales
            - número total de goles de los equipos visitantes
            - suma total de todos los goles
    """

    home_goals = data["FTHG"].sum()
    away_goals = data["FTAG"].sum()
    total_goals = home_goals + away_goals

    return home_goals, away_goals, total_goals


def fun_total_goals_by_team(data) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Calcula los goles totales por cada equipo local, visitante y el total de goles entre ambos.

    Args:
       data: DataFrame

    Returns:
        tuple[DataFrame, DataFrame, DataFrame]:
            - dataframe con el número total de goles de los equipos locales
            - dataframe con el número total de goles de los equipos visitantes
            - dataframe con la suma total de todos los goles
    """

    home_goals = data.groupby("HomeTeam")["FTHG"].sum()
    home_goals_by_team = home_goals.reset_index()
    home_goals_by_team.columns = ["Team", "Home_Goals"]

    away_goals = data.groupby("AwayTeam")["FTAG"].sum()
    away_goals_by_team = away_goals.reset_index()
    away_goals_by_team.columns = ["Team", "Away_Goals"]

    total_goals_by_team = pd.merge(home_goals_by_team, away_goals_by_team, how="outer")
    total_goals_by_team["Total_Goals"] = (
         total_goals_by_team["Home_Goals"] + away_goals_by_team["Away_Goals"]
        )

    return home_goals_by_team, away_goals_by_team, total_goals_by_team


def fun_summary_1996_2025(home_goals_by_team, away_goals_by_team, df_total_points_by_team, total_goals_by_team) -> pd.DataFrame:
    """

    Función que unifica los datos de los dataframes:
       - home_goals_by_team: goles totales por cada equipo local,
       - away_goals_by_team: goles totales por cada equipo visitante,
       - total_goals_by_team: goles totales por cada equipo,
       - df_total_points_by_team: puntos totales por cada equipo

     Args:
        home_goals_by_team : DataFrame
        away_goals_by_team : DataFrame
        total_goals_by_team : DataFrame
        df_total_points_by_team : DataFrame

    Returns:
        pandas.DataFrame = summary_1996_2025
    """

    summary_1996_2025 = (home_goals_by_team
                         .merge(away_goals_by_team, how="outer")
                         .merge(total_goals_by_team, how="outer")
                         .merge(df_total_points_by_team, how="outer"))

    return summary_1996_2025


def podium(summary_1996_2025) -> None:
    """
    Crea una gráfica de podium con los 3 mejores equipos según sus puntos.

    Args:
        pandas.DataFrame : summary_1996_2025

    Returns:
        None
    """

    lista_podium = summary_1996_2025.sort_values("Total_Points", ascending=False).head(3)

    plt.figure(figsize=(10, 7))
    plt.bar(["2º", "1º", "3º"]
            , [lista_podium["Total_Points"].iloc[1],
               lista_podium["Total_Points"].iloc[0],
               lista_podium["Total_Points"].iloc[2]
               ]
            , color=["silver", "gold", "#cd7f32"]
            )

    plt.text("1º", lista_podium["Total_Points"].iloc[0], lista_podium["Team"].iloc[0], ha="center")
    plt.text("2º", lista_podium["Total_Points"].iloc[1], lista_podium["Team"].iloc[1], ha="center")
    plt.text("3º", lista_podium["Total_Points"].iloc[2], lista_podium["Team"].iloc[2], ha="center")

    plt.title("Podium")
    plt.yticks([])
    plt.xticks([])

    # Guardamos la gráfica en la carpeta img
    plt.savefig(f"img/grafica_ex6_{config.NOM_ALUMNE}_{config.DATE_TIME}.png")

    plt.show()
    plt.close()
