import networkx as nx

from database import dao
from database.dao import DAO

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.DiGraph()
    def build_graph(self, soglia):
        self.G.clear()

        aeroporti = DAO.get_all_airports()
        voli = DAO.get_all_voli()

        voli_per_stato = {}
        archi_stati = {}

        for volo in voli:
            s1 = None
            s2 = None
            for a in aeroporti:
                if a.ID == volo.ORIGIN_AIRPORT_ID:
                    s1 = a.STATE
                if a.ID == volo.DESTINATION_AIRPORT_ID:
                    s2 = a.STATE
                if s1 is not None and s2 is not None:
                    break

            if s1 is not None and s2 is not None and s1 != s2:
                voli_per_stato[s1] = voli_per_stato.get(s1, 0) + volo.n_voli
                archi_stati[(s1, s2)] = archi_stati.get((s1, s2), 0) + volo.n_voli

        for stato, totale in voli_per_stato.items():
            if totale >= soglia:
                self.G.add_node(stato)

        for (s1, s2), peso in archi_stati.items():
            if self.G.has_node(s1) and self.G.has_node(s2):
                self.G.add_edge(s1, s2, weight=peso)