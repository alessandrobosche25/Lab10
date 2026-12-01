import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        valore = self._view.importo_medio_minimo.value

        if valore is None or valore.strip() == "":
            self._view.show_alert("Inserire un importo medio minimo!")
            return

        try:
            soglia = float(valore.strip().replace(",", "."))
        except ValueError:
            self._view.show_alert("L'importo deve essere un numero!")
            return

        if soglia < 0:
            self._view.show_alert("L'importo non può essere negativo!")
            return

        self._model.costruisci_grafo(soglia)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Filiali (nodi): {self._model.get_num_nodes()}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Collegamenti (archi): {self._model.get_num_edges()}"))
        self._view.lista_visualizzazione.controls.append(ft.Text("Collegamenti con importo medio >= soglia:"))

        for filiale_1, filiale_2, dati in self._model.get_all_edges():
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{filiale_1} ↔ {filiale_2} | Importo medio: {dati['weight']:.2f} €")
            )

        self._view.update()