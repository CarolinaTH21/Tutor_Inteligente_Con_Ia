# animaciones.py

import time


def animacion_carga(app, mensaje):

    puntos = 0

    while getattr(app, "cargando", False):

        texto = mensaje + ("." * puntos)

        app.after(
            0,
            lambda t=texto:
            app.mostrar_texto(t)
        )

        puntos += 1

        if puntos > 3:
            puntos = 0

        time.sleep(0.5)