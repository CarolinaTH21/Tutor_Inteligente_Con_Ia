from ListaDobleEnlazada import ListaDobleEnlazada


class Historial:

    def __init__(self):

        self.lista = ListaDobleEnlazada()

    def guardar(self, tema):

        self.lista.insertar_final(tema)

    def obtener(self):

        return self.lista.obtener_historial()