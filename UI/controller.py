import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):
        if getattr(self._model, "G", None) is None:
            return

        try:
            n_voli = int(self._view.txtNumVoliMinimo.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per i voli.")
            return

        self._model.build_graph(n_voli)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Grafo calcolato: {self._model.G.number_of_nodes()} nodi, {self._model.G.number_of_edges()} archi")
        )
        self._view._page.update()
    def handle_statiRaggiungibili(self, e):
       pass

