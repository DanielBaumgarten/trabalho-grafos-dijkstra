class Grafo:

    def __init__(self):
        self.grafo = {}

    def adicionar_aresta(self, origem, destino, distancia):

        if origem not in self.grafo:
            self.grafo[origem] = []

        if destino not in self.grafo:
            self.grafo[destino] = []

        self.grafo[origem].append((destino, distancia))
        self.grafo[destino].append((origem, distancia))