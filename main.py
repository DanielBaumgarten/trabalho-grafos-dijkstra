from grafo import Grafo
from dijkstra import dijkstra


grafo = Grafo()

grafo.carregar_arquivo("rotas.txt")

print("==== SISTEMA DE ROTAS ====")

origem = input("Cidade de origem: ")
destino = input("Cidade de destino: ")

distancia, caminho = dijkstra(
    grafo.grafo,
    origem,
    destino
)

print("\nMenor distância:", distancia, "km")

print("\nCaminho encontrado:")

for cidade in caminho:
    print(cidade)