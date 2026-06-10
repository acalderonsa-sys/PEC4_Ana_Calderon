"""
Ex4: análisis de partidos ganados en casa/fuera

    Este módulo contiene funciones para:
        - Calcula las victorias locales, las victorias de los visitantes y los empates
        - Visualizar estos resultados mediante un gráfico de barras
"""

import pandas as pd
import matplotlib.pyplot as plt
import config

def ftr(data) -> pd.DataFrame:
    """
    Calcula el número de partidos que han ganado los locales, los visitantes
    y los partidos empatados.

    La función filtra la columna 'FTR' del DataFrame y cuenta cuántos
    partidos han terminado con cada resultado:
    - 'H': victoria del equipo local
    - 'A': victoria del equipo visitante
    - 'D': empate

    Args:
        data: DataFrame

    Returns:
        df_ftr: DataFrame
    """
    ftr_home = data[data["FTR"]=="H"].shape[0]
    ftr_away = data[data["FTR"]=="A"].shape[0]
    ftr_draw = data[data["FTR"]=="D"].shape[0]

    df_ftr = pd.DataFrame({"ftr_home" : [ftr_home]
                      , "ftr_away" : [ftr_away]
                      , "ftr_draw" : [ftr_draw]
                       })
    return df_ftr

def plot_ftr(df_ftr) -> None:
    """
   Genera un diagrama de barras (bar) para visualizar el número de
   partidos que han ganado los locales, que han ganado los visitantes
   o que han quedado en empate.

   Args:
        pd.DataFrame: ftr

   Returns:
       None
   """

    plt.figure(figsize=(12, 5))
    plt.bar(["H", "A", "D"], [df_ftr["ftr_home"][0], df_ftr["ftr_away"][0], df_ftr["ftr_draw"][0]])

    plt.title("Partidos ganados por locales, visitantes y empates")
    plt.xlabel("Tipo de Resultado")
    plt.ylabel("Número de partidos")

    # Guardamos la gráfica en la carpeta img
    plt.savefig(f"img/grafica_ex4_{config.NOM_ALUMNE}_{config.DATE_TIME}.png")

    plt.show()
    plt.close()
