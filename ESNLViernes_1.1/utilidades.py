# utilidades.py

def imprimir_arbol(nodo, nivel=0):

    espacio = "   " * nivel

    resultado = f"{espacio}└── {nodo['valor']}\n"

    hijos = nodo.get("hijos", [])

    for hijo in hijos:

        resultado += imprimir_arbol(
            hijo,
            nivel + 1
        )

    return resultado