
import networkx as nx
import matplotlib.pyplot as plt
"""Enunciado del Ejercicio: "Red de Transporte Urbano"
Problema:

Una pequeña red de transporte público conecta 4 estaciones principales: Estación Central, Norte, Sur y Este.

La Estación Central se conecta directamente con las estaciones Norte, Sur y Este.

Las estaciones Norte y Este también se conectan entre sí por un carril auxiliar.

La estación Oeste acaba de ser construida y aún no tiene conexiones con ninguna otra estación."""

#Conocimientos previos:
"""Grafos no dirigidos: No tienen una direccion fija y la relacion entre sus nodos es bidireccional.

    Grafos dirigidos: Tienen una direccion especifica y la relacion entre sus nodos es unidireccional.
"""

print("Red de Transporte Urbano")
#1.-Creamos un grafo no Dirigido
Grafo_red = nx.Graph()
#2.- Agregamos los ndoo o vertices como estaciones de transporte
Grafo_red.add_nodes_from(["Central", "Norte", "Sur", "Este", "Oeste"])

#3.-Agregamos las aristas o rutas
rutas = [("Central", "Norte"), ("Central", "Sur"), ("Central", "Este"), ("Norte", "Este"), ("Central", "Oeste")]
Grafo_red.add_edges_from(rutas)

print("Conexiones por estaciones:")
print("------------------------------")
print(f"Estaciones: {list(Grafo_red.nodes())}")
print("------------------------------")
for ruta in Grafo_red.nodes():
    conexion = list(Grafo_red.neighbors(ruta))
    print(f"{ruta} conectada con: {conexion if conexion else 'No tiene conexiones'}")

# 5. DIBUJAR EL GRAFO VISUALMENTE

# Definimos la posición visual de cada nodo (para que se vea ordenado)
pos = nx.spring_layout(Grafo_red, seed=42)

# Crear la figura de la gráfica
plt.figure(figsize=(8, 6))

# Dibujar los nodos (círculos)
nx.draw_networkx_nodes(Grafo_red, pos, node_size=2000, node_color="skyblue")

# Dibujar las aristas (líneas de conexión)
nx.draw_networkx_edges(Grafo_red, pos, width=2, edge_color="gray")

# Dibujar las etiquetas con los nombres de las estaciones
nx.draw_networkx_labels(Grafo_red, pos, font_size=12, font_weight="bold", font_color="black")

# Personalizar el título y mostrar
plt.title("Red de Transporte Urbano (Grafo No Dirigido)", fontsize=14, fontweight="bold")
plt.axis("off")  # Oculta los ejes numéricos para que solo se vea la red
plt.show()

