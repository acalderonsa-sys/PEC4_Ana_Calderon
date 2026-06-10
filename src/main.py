"""
Script principal del proyecto de análisis de LaLiga.
Ejecuta los ejercicios de forma incremental con el parámetro -ex.
"""

import argparse
from exercises.ex1 import load_and_eda, plot_home_away_goals
from exercises.ex2 import total_matches, plot_matches_team_total
from exercises.ex3 import goals_distribution, plot_goals_distribution
from exercises.ex4 import ftr, plot_ftr
from exercises.ex5 import add_points, fun_total_points, alltime_winner
from exercises.ex6 import fun_total_goals, fun_total_goals_by_team, fun_summary_1996_2025,podium
from exercises.ex7 import graf

def main(ex) -> None:
    """
    Ejecuta de forma incremental los ejercicios del proyecto de análisis de LaLiga.

    Args:
       int : ex (1 al 7)

   Returns:
       None
    """

    if ex >= 1:
        print("\n------ EX1 ------")
        data = load_and_eda('data/LaLiga_Matches.csv')
        print(data.head(5))
        plot_home_away_goals(data)

    if ex >= 2:
        print("\n------ EX2 ------")
        matches_team_total = total_matches(data)
        print(matches_team_total.head(10))
        print("Equipos con más partidos:"
              , matches_team_total.sort_values(by="Matches", ascending=False))
        plot_matches_team_total(matches_team_total)

    if ex >= 3:
        print("\n------ EX3 ------")
        distr_goals_home, distr_goals_away = goals_distribution(data)
        print(distr_goals_home, distr_goals_away)
        plot_goals_distribution(distr_goals_home, distr_goals_away)

    if ex >= 4:
        print("\n------ EX4 ------")
        df_ftr = ftr(data)
        print(df_ftr)

        # hacemos el sumatorio
        total = df_ftr["ftr_home"].iloc[0] + df_ftr["ftr_away"].iloc[0] + df_ftr["ftr_draw"].iloc[0]
        # Calculamos el porcentaje de partidos ganados por los locales
        porcentaje_total = (df_ftr["ftr_home"].iloc[0] / total) * 100
        print("Porcentaje de victorias de los locales", porcentaje_total)

        plot_ftr(df_ftr)

    if ex >= 5:
        print("\n------ EX5 ------")
        data = add_points(data)
        print(data.head(10))

        total_points_by_team, df_total_points_by_team = fun_total_points(data)
        print(df_total_points_by_team.head(10))

        winner = alltime_winner(total_points_by_team)
        print(f"El equipo ganador es {winner.index[0]} con {winner.iloc[0]} puntos")

    if ex >= 6:
        print("\n------ EX6 ------")

        home_goals, away_goals, total_goals = fun_total_goals(data)
        print(f"Home Goals:{home_goals}, Away Goals: {away_goals}, Total Goals: {total_goals}")

        home_goals_by_team, away_goals_by_team, total_goals_by_team = fun_total_goals_by_team(data)
        print(total_goals_by_team.head(10))

        summary_1996_2025 = fun_summary_1996_2025(home_goals_by_team
                                                , away_goals_by_team
                                                , df_total_points_by_team
                                                , total_goals_by_team)
        print(summary_1996_2025.head(10))

        podium(summary_1996_2025)

    if ex >= 7:
        print("\n------ EX7 ------")
        selected_teams = total_points_by_team.sort_values(ascending=False).head(5).index.tolist()
        graf(data, selected_teams)




if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-ex", type=int, required=True)
    args = parser.parse_args()

    main(args.ex)
