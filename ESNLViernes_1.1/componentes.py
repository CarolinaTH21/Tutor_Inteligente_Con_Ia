# componentes.py

import customtkinter as ctk


# ======================================
# PANEL IZQUIERDO
# ======================================

def crear_panel_menu(app):

    app.panel_menu = ctk.CTkFrame(
        app,
        width=340
    )

    app.panel_menu.pack(
        side="left",
        fill="y",
        padx=10,
        pady=10
    )

    # ==================================
    # TÍTULO
    # ==================================

    titulo = ctk.CTkLabel(

        app.panel_menu,

        text=" Árbol de Temas",

        font=("Arial", 28, "bold")
    )

    titulo.pack(pady=20)

    # ==================================
    # RUTA
    # ==================================

    app.label_ruta = ctk.CTkLabel(

        app.panel_menu,

        text=" Ruta:\nInicio",

        wraplength=260,

        justify="left",

        font=("Arial", 14)
    )

    app.label_ruta.pack(pady=10)

    # ==================================
    # SCROLL TEMAS
    # ==================================

    app.frame_botones = ctk.CTkScrollableFrame(

        app.panel_menu,

        width=260,
        height=400
    )

    app.frame_botones.pack(
        pady=10,
        padx=10,
        fill="both",
        expand=True
    )

    # ==================================
    # BOTÓN EVALUACIÓN
    # ==================================

    app.btn_evaluacion = ctk.CTkButton(

        app.panel_menu,

        text=" Generar Evaluación",

        height=45,

        state="disabled",

        command=app.generar_practica
    )

    app.btn_evaluacion.pack(
        pady=10,
        padx=20,
        fill="x"
    )

    # ==================================
    # BOTÓN PDF
    # ==================================

    app.btn_pdf = ctk.CTkButton(

        app.panel_menu,

        text=" Exportar PDF",

        height=45,

        state="disabled",

        command=app.exportar_pdf_actual
    )

    app.btn_pdf.pack(
        pady=10,
        padx=20,
        fill="x"
    )

    # ==================================
    # BOTÓN VOLVER
    # ==================================

    app.btn_inicio = ctk.CTkButton(

        app.panel_menu,

        text="⬅ Volver al Inicio",

        height=45,

        command=app.volver_inicio
    )

    app.btn_inicio.pack(
        pady=10,
        padx=20,
        fill="x"
    )


# ======================================
# PANEL DERECHO
# ======================================

def crear_panel_contenido(app):

    app.panel_contenido = ctk.CTkFrame(app)

    app.panel_contenido.pack(

        side="right",

        fill="both",

        expand=True,

        padx=10,
        pady=10
    )

    # ==================================
    # TÍTULO
    # ==================================

    app.label_tema = ctk.CTkLabel(

        app.panel_contenido,

        text="Bienvenido",

        font=("Arial", 30, "bold")
    )

    app.label_tema.pack(pady=20)

    # ==================================
    # TEXTBOX
    # ==================================

    app.texto = ctk.CTkTextbox(

        app.panel_contenido,

        wrap="word",

        font=("Consolas", 15)
    )

    app.texto.pack(

        fill="both",

        expand=True,

        padx=20,
        pady=20
    )

    # ==================================
    # MENSAJE INICIAL
    # ==================================

    app.texto.insert(

        "1.0",

        " Bienvenido al Tutor Inteligente con IA\n\n"
        "Selecciona un tema para comenzar.\n\n"
        "El sistema puede generar:\n"
        "- Explicaciones\n"
        "- Evaluaciones\n"
        "- Ejercicios prácticos\n"
        "- PDF"
    )