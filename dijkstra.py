import heapq


def dijkstra(grafo, origem, destino):
    distancias = {
        cidade: float("inf")
        for cidade in grafo
    }

    distancias[origem] = 0

    anteriores = {}

    fila = [(0, origem)]

    while fila:
        distancia_atual, cidade_atual = heapq.heappop(fila)

        if cidade_atual == destino:
            break

        for vizinho, peso in grafo[cidade_atual]:

            nova_distancia = distancia_atual + peso

            if nova_distancia < distancias[vizinho]:

                distancias[vizinho] = nova_distancia

                anteriores[vizinho] = cidade_atual

                heapq.heappush(
                    fila,
                    (nova_distancia, vizinho)
                )

    caminho = []
    atual = destino

    while atual in anteriores:
        caminho.insert(0, atual)
        atual = anteriores[atual]

    caminho.insert(0, origem)

    return distancias[destino], caminho