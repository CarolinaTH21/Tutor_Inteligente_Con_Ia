# navegacion.py

import threading

from ia import (
    generar_explicacion,
    generar_evaluacion
)


# ======================================
# ACTUALIZAR MENÚ
# ======================================

def actualizar_menu(app):

    for widget in app.frame_botones.winfo_children():

        widget.destroy()

    hijos = app.nodo_actual.get("hijos", [])

    # ==================================
    # MOSTRAR RUTA
    # ==================================

    if app.camino:

        ruta = " > ".join(app.camino)

    else:

        ruta = "Inicio"

    app.label_ruta.configure(
        text=f" Ruta:\n{ruta}"
    )

    # ==================================
    # CREAR BOTONES
    # ==================================

    for hijo in hijos:

        boton = app.crear_boton_tema(

            hijo,

            f"└── {hijo['valor']}"
        )

        boton.pack(
            fill="x",
            pady=5,
            padx=5
        )


# ======================================
# SELECCIONAR TEMA
# ======================================

def seleccionar_tema(app, nodo):

    app.nodo_actual = nodo

    app.camino.append(
        nodo["valor"]
    )

    actualizar_menu(app)

    hijos = nodo.get("hijos", [])

    # ==================================
    # SI ES TEMA FINAL
    # ==================================

    if not hijos:

        app.label_tema.configure(
            text=nodo["valor"]
        )

        app.mostrar_texto(
            "⏳ Generando explicación..."
        )

        hilo = threading.Thread(

            target=cargar_explicacion,

            args=(app, nodo)
        )

        hilo.start()


# ======================================
# CARGAR EXPLICACIÓN
# ======================================

def cargar_explicacion(app, nodo):

    try:

        explicacion = generar_explicacion(

            nodo["valor"],
            app.camino
        )

        def actualizar():

            app.mostrar_texto(explicacion)

            # HABILITAR EVALUACIÓN

            app.btn_evaluacion.configure(
                state="normal"
            )

        app.after(0, actualizar)

    except Exception as e:

        app.after(

            0,

            lambda:
            app.mostrar_texto(
                f" Error:\n\n{e}"
            )
        )


# ======================================
# CARGAR EVALUACIÓN
# ======================================

def cargar_evaluacion(app):

    try:

        evaluacion = generar_evaluacion(
            app.camino
        )

        def actualizar():

            app.mostrar_texto(evaluacion)

            # HABILITAR PDF

            app.btn_pdf.configure(
                state="normal"
            )

        app.after(0, actualizar)

    except Exception as e:

        app.after(

            0,

            lambda:
            app.mostrar_texto(
                f" Error:\n\n{e}"
            )
        )