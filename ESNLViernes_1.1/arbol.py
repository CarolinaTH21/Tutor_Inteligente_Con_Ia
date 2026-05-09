##arbol.py
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


def insertar(raiz, valor):
    if raiz is None:
        return Nodo(valor)

    if valor < raiz.valor:
        raiz.izquierdo = insertar(raiz.izquierdo, valor)
    else:
        raiz.derecho = insertar(raiz.derecho, valor)

    return raiz


def inorden(raiz):
    if raiz:
        inorden(raiz.izquierdo)
        print(raiz.valor)
        inorden(raiz.derecho)


def preorden(raiz):
    if raiz:
        print(raiz.valor)
        preorden(raiz.izquierdo)
        preorden(raiz.derecho)


def postorden(raiz):
    if raiz:
        postorden(raiz.izquierdo)
        postorden(raiz.derecho)
        print(raiz.valor)


