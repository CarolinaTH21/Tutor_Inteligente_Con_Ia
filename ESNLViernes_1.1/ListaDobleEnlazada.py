class Nodo:

    def __init__(self, dato):

        self.dato = dato
        self.siguiente = None
        self.anterior = None


class ListaDobleEnlazada:

    def __init__(self):

        self.cabeza = None

    def insertar_final(self, dato):

        nuevo = Nodo(dato)

        if not self.cabeza:

            self.cabeza = nuevo
            return

        actual = self.cabeza

        while actual.siguiente:

            actual = actual.siguiente

        actual.siguiente = nuevo
        nuevo.anterior = actual

    def obtener_historial(self):

        datos = []

        actual = self.cabeza

        while actual:

            datos.append(actual.dato)

            actual = actual.siguiente

        return datos