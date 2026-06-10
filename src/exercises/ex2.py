"""
Ex2 : Análisis de los partidos totales jugados

    Este módulo contiene funciones para:
        - Calcular el número total de partidos jugados por cada equipo en cada año.
        - Identificar los equipos que se encuentran en primera división durante más tiempo.
        - Visualizar los partidos totales por equipo mediante un gráfico de barras.
"""

import pandas as pd
import matplotlib.pyplot as plt
import config


def total_matches(data) -> pd.DataFrame:
    """
   Calcula el número total de partidos jugados por cada equipo.

   La función recorre el DataFrame de entrada y cuenta cuántas veces
   aparece cada equipo tanto como local (HomeTeam) como visitante (AwayTeam).
   Finalmente, genera un nuevo DataFrame con el total de partidos
   que ha jugado cada equipo.

   Args:
       data : DataFrame

   Returns:
       matches_team_total : DataFrame
   """

    dic_matches = {}

    for _, row in data.iterrows():
        equipos = [row["HomeTeam"], row["AwayTeam"]]
        for equipo in equipos:
            if equipo in dic_matches:
                dic_matches[equipo] += 1
            else:
                dic_matches[equipo] = 1

    matches_team_total = pd.DataFrame(list(dic_matches.items()), columns=["Team", "Matches"])
    return matches_team_total

def plot_matches_team_total(matches_team_total) -> None:
    """
    Genera un diagrama de barras (bar) para visualizar el número de
    partidos jugador por cada equipo.

    Args:
         matches_team_total : DataFrame

    Returns:
        None
    """
    plt.figure(figsize=(12, 5))

    plt.bar(matches_team_total["Team"], matches_team_total["Matches"])
    plt.xticks(rotation=90)
    plt.title("Partidos por Equipos")
    plt.xlabel("Equipos")
    plt.ylabel("Número de partido totales")

    # Guardamos la gráfica en la carpeta img
    plt.savefig(f"img/grafica_ex2_{config.NOM_ALUMNE}_{config.DATE_TIME}.png")

    plt.show()
    plt.close()
