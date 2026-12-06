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

    def carregar_arquivo(self, nome_arquivo):

        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                origem, destino, distancia = linha.split()

                self.adicionar_aresta(
                    origem,
                    destino,
                    int(distancia)
                )