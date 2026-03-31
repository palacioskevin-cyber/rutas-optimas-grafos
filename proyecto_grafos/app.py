# ACTIVIDAD - GRAFOS EN WEB
# Autor: Kevin Palacios 

import streamlit as st
import heapq
from functools import lru_cache
import time
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(page_title="Rutas Óptimas", layout="centered")

st.title(" Aplicación de Rutas Óptimas (Grafos)")

# GRAFO

def crear_grafo():
    return {
        'A': {'B': 6, 'C': 3},
        'B': {'A': 6, 'C': 2, 'D': 5},
        'C': {'A': 3, 'B': 2, 'D': 3, 'E': 4},
        'D': {'B': 5, 'C': 3, 'E': 2, 'F': 3},
        'E': {'C': 4, 'D': 2, 'F': 5},
        'F': {'D': 3, 'E': 5}
    }

# VER GRAFO

def dibujar_grafo(grafo, ruta=None):
    G = nx.Graph()

    for nodo, vecinos in grafo.items():
        for vecino, peso in vecinos.items():
            G.add_edge(nodo, vecino, weight=peso)

    pos = nx.spring_layout(G)

    plt.figure()
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000)

    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    if ruta:
        edges = list(zip(ruta, ruta[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='red', width=3)

    st.pyplot(plt)


# DIJKSTRA
def dijkstra(graph, start, end):
    queue = [(0, start)]
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {}

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_node == end:
            break

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(queue, (distance, neighbor))

    path = []
    node = end
    while node in previous:
        path.append(node)
        node = previous[node]

    path.append(start)
    path.reverse()

    return path, distances[end]


# TSP (HAMILTON)

@lru_cache(None)
def tsp(mask, pos, dist, n):
    if mask == (1 << n) - 1:
        return dist[pos][0]

    ans = float('inf')
    for city in range(n):
        if mask & (1 << city) == 0:
            new_ans = dist[pos][city] + tsp(mask | (1 << city), city, dist, n)
            ans = min(ans, new_ans)

    return ans

# INTERFAZ
grafo = crear_grafo()
nodos = list(grafo.keys())

st.subheader(" Visualización del grafo")
dibujar_grafo(grafo)


# DIJKSTRA VER

st.subheader(" Ruta más corta (Dijkstra)")

inicio = st.selectbox("Nodo inicial", nodos)
fin = st.selectbox("Nodo final", nodos)

if st.button("Calcular ruta más corta"):
    start_time = time.time()
    ruta, costo = dijkstra(grafo, inicio, fin)
    end_time = time.time()

    st.success(f"Ruta: {' → '.join(ruta)}")
    st.info(f"Movimiento total: {costo}")
    st.write(f"Tiempo de ejecución: {end_time - start_time:.6f} segundos")

    #GRAFICO
    dibujar_grafo(grafo, ruta)


# TSP VER
st.subheader(" Ciclo Óptimo (Hamilton - TSP)")

if st.button("Calcular ciclo óptimo"):
    nodos_lista = list(grafo.keys())
    n = len(nodos_lista)

    dist = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if nodos_lista[j] in grafo[nodos_lista[i]]:
                dist[i][j] = grafo[nodos_lista[i]][nodos_lista[j]]
            else:
                dist[i][j] = float('inf')

    start_time = time.time()
    resultado = tsp(1, 0, tuple(tuple(row) for row in dist), n)
    end_time = time.time()

    st.warning(f"Movimiento mínimo del ciclo: {resultado}")
    st.write(f"Tiempo de ejecución: {end_time - start_time:.6f} segundos")

    st.write("Visualización del grafo (ciclo general)")
    dibujar_grafo(grafo)


# RENDIMIENTO

st.subheader(" Pruebas de Rendimiento")

if st.button("Ejecutar pruebas"):
    tamaños = [5, 10, 20]
    tiempos = []

    for t in tamaños:
        start_time = time.time()

        for _ in range(t*10):
            dijkstra(grafo, 'A', 'F')

        end_time = time.time()
        tiempos.append(end_time - start_time)

    plt.figure()
    plt.plot(tamaños, tiempos, marker='o')
    plt.title("Rendimiento de Dijkstra")
    plt.xlabel("Número de iteraciones")
    plt.ylabel("Tiempo (segundos)")

    st.pyplot(plt)


# INF cdFINAL

st.markdown("""
#  Grafos - Rutas Óptimas

## Algoritmos usados:
- Dijkstra → O((V + E) log V)
- TSP (Programación dinámica) → O(n² · 2ⁿ)

## rEcursos:
- Python
- Streamlit
- NetworkX
- Matplotlib
            
:D
""")