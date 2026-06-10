"""
Ex7:
    Construye un grafo de enfrentamientos entre los 5 mejores equipos.

    Cada nodo representa un equipo y cada arista representa los partidos
    jugados entre dos equipos. El peso de la arista indica el número de
    enfrentamientos.
"""

import networkx as nx
import matplotlib.pyplot as plt
import config


def graf(data, selected_teams):
    """
    Construye y visualiza un grafo de enfrentamientos entre los cinco mejores
    equipos, los que hayan obtenido mayor puntuación acumulada.

    Args:
        data: DataFrame
        selected_teams: list

    Returns:
        None
    """

    # Filtramos los equipos locales y visitantes que estén en la lista selected_team
    filtered_data = data[
        (data["HomeTeam"].isin(selected_teams)) & (data["AwayTeam"].isin(selected_teams))
        ]

    # Creamos el grafo vacío
    graph = nx.Graph()

    for _, row in filtered_data.iterrows():
        home = row["HomeTeam"]
        away = row["AwayTeam"]

        if graph.has_edge(home, away):
            graph[home][away]["weight"] += 1
        else:
            graph.add_edge(home, away, weight=1)

    plt.figure(figsize=(8, 6))
    pos = nx.spring_layout(graph, seed=42)
    nx.draw(graph, pos, with_labels=True, font_weight='bold')
    edge_labels = nx.get_edge_attributes(graph, "weight")

    nx.draw_networkx_edge_labels(
        graph,
        pos,
        edge_labels=edge_labels
    )

    # Guardamos la gráfica en la carpeta img
    plt.savefig(f"img/grafica_ex7_{config.NOM_ALUMNE}_{config.DATE_TIME}.png")

    plt.show()
    plt.close()
