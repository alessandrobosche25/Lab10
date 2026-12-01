from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        self.G.clear()

        self._nodes = DAO.get_filiali()
        id_map = {filiale.id: filiale for filiale in self._nodes}
        self.G.add_nodes_from(self._nodes)

        self._edges = DAO.get_collegamenti()
        for collegamento in self._edges:
            importo_medio = collegamento["importo_totale"] / collegamento["numero_bonifici"]
            if importo_medio >= threshold:
                filiale_1 = id_map[collegamento["id_filiale_1"]]
                filiale_2 = id_map[collegamento["id_filiale_2"]]
                self.G.add_edge(filiale_1, filiale_2, weight=importo_medio)

    def get_num_edges(self):
        return self.G.number_of_edges()

    def get_num_nodes(self):
        return self.G.number_of_nodes()

    def get_all_edges(self):
        return self.G.edges(data=True)