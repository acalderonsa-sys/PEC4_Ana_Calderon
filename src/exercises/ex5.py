"""
Ex5: Clasificación global 1995-2025

    Este módulo contiene funciones para:
        - Asignar los puntos a cada equipo según el resultado.
        - Calcula el total de puntos acumulados por cada equipo.
        - Determinar el equipo ganador de la liga y sus puntos.
"""

import pandas as pd


def add_points(data) -> pd.DataFrame:
    """
    La función añade al dataset dos nuevas columnas 'points_home' y 'points_away'.

    Estas columnas son los puntos obtenidos por cada equipo, los valores que pueden coger son:
    - Victoria local: 3 puntos para el local, 0 para el visitante.
    - Victoria visitante: 0 puntos para el local, 3 para el visitante.
    - Empate: 1 punto para cada equipo.

    Args:
        data: DataFrame

    Returns:
        data: DataFrame
    """

    data["points_home"] = 0
    data["points_away"] = 0

    # Victoria local
    data.loc[data["FTHG"] > data["FTAG"], "points_home"] = 3
    data.loc[data["FTHG"] > data["FTAG"], "points_away"] = 0

    # Victoria visitante
    data.loc[data["FTHG"] < data["FTAG"], "points_home"] = 0
    data.loc[data["FTHG"] < data["FTAG"], "points_away"] = 3

    # Empate
    data.loc[data["FTHG"] == data["FTAG"], "points_home"] = 1
    data.loc[data["FTHG"] == data["FTAG"], "points_away"] = 1

    return data


def fun_total_points(data) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    La función suma los puntos obtenidos por cada equipo como local y como visitante desde 1995
    utilizando las columnas 'points_home' y 'points_away'.

    Args:
        data = DataFrame

    Returns:
        Tuple: Una serie [total_points_by_team] y un dataframe [df_total_points_by_team]
    """

    total_home_points = data.groupby("HomeTeam")["points_home"].sum()
    total_away_points = data.groupby("AwayTeam")["points_away"].sum()

    total_points_by_team = total_home_points.add(total_away_points, fill_value=0)

    df_total_points_by_team = total_points_by_team.reset_index()
    df_total_points_by_team.columns = ["Team", "Total_Points"]

    return total_points_by_team, df_total_points_by_team


def alltime_winner(df_total_points_by_team) -> pd.Series:
    """
    La función devuelve el ganador de esta liga histórica,
    es decir el equipo que ha acumulado más puntos.

    Args:
        df_total_points_by_team : DataFrame
    Returns:
        winner : Series (ganador de la liga y sus puntos)
    """
    winner = df_total_points_by_team.sort_values(ascending=False).head(1)

    return winner
