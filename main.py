from grafo import Grafo
from dijkstra import dijkstra


grafo = Grafo()

grafo.carregar_arquivo("rotas.txt")

print("==== SISTEMA DE ROTAS ====")

origem = input("Cidade de origem: ")
destino = input("Cidade de destino: ")

if origem not in grafo.grafo:

    print("Cidade de origem não encontrada.")
    exit()

if destino not in grafo.grafo:

    print("Cidade de destino não encontrada.")
    exit()

distancia, caminho = dijkstra(
    grafo.grafo,
    origem,
    destino
)

print("\nMenor distância:", distancia, "km")

print("\nCaminho encontrado:")

print(" -> ".join(caminho))