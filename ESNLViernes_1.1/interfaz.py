# interfaz.py

import json
import threading
import customtkinter as ctk

from tkinter import messagebox

from componentes import (
    crear_panel_menu,
    crear_panel_contenido
)

from navegacion import (
    actualizar_menu,
    seleccionar_tema,
    cargar_evaluacion
)

from pdf_exportador import exportar_pdf


# ======================================
# CONFIGURACIÓN
# ======================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ======================================
# APP PRINCIPAL
# ======================================

class App(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Tutor Inteligente con IA")
        self.geometry("1250x750")

        # ==================================
        # VARIABLES
        # ==================================

        self.raiz_json = None

        self.nodo_actual = None

        self.camino = []

        self.texto_actual = ""

        # ==================================
        # CARGAR JSON
        # ==================================

        self.cargar_json()

        # ==================================
        # CREAR INTERFAZ
        # ==================================

        crear_panel_menu(self)

        crear_panel_contenido(self)

        actualizar_menu(self)

    # ======================================
    # CARGAR JSON
    # ======================================

    def cargar_json(self):

        try:

            with open(
                "sistema.json",
                encoding="utf-8"
            ) as archivo:

                self.raiz_json = json.load(archivo)

                self.nodo_actual = self.raiz_json

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"No se encontró sistema.json\n\n{e}"
            )

            self.destroy()

    # ======================================
    # CREAR BOTÓN TEMA
    # ======================================

    def crear_boton_tema(self, hijo, texto):

        boton = ctk.CTkButton(

            self.frame_botones,

            text=texto,

            height=45,

            anchor="w",

            font=("Arial", 16),

            command=lambda:
            seleccionar_tema(self, hijo)
        )

        return boton

    # ======================================
    # MOSTRAR TEXTO
    # ======================================

    def mostrar_texto(self, contenido):

        self.texto.delete("1.0", "end")

        self.texto.insert(
            "1.0",
            str(contenido)
        )

        self.texto_actual = str(contenido)

    # ======================================
    # GENERAR EVALUACIÓN
    # ======================================

    def generar_practica(self):

        self.label_tema.configure(
            text=" Evaluación"
        )

        self.mostrar_texto(
            " Generando evaluación..."
        )

        self.btn_evaluacion.configure(
            state="disabled"
        )

        hilo = threading.Thread(

            target=cargar_evaluacion,

            args=(self,)
        )

        hilo.start()

    # ======================================
    # EXPORTAR PDF
    # ======================================

    def exportar_pdf_actual(self):

        if not self.texto_actual.strip():

            messagebox.showwarning(
                "Advertencia",
                "No hay contenido para exportar"
            )

            return

        try:

            ruta = exportar_pdf(

                self.texto_actual,

                self.camino
            )

            messagebox.showinfo(
                "PDF generado",
                f"PDF exportado correctamente:\n\n{ruta}"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"No se pudo exportar el PDF\n\n{e}"
            )

    # ======================================
    # VOLVER AL INICIO
    # ======================================

    def volver_inicio(self):

        self.camino = []

        self.nodo_actual = self.raiz_json

        self.texto_actual = ""

        self.btn_evaluacion.configure(
            state="disabled"
        )

        self.btn_pdf.configure(
            state="disabled"
        )

        self.label_tema.configure(
            text="Bienvenido"
        )

        self.mostrar_texto(

            " Bienvenido al Tutor Inteligente con IA\n\n"
            "Selecciona un tema para comenzar.\n\n"
            "El sistema puede generar:\n"
            "- Explicaciones\n"
            "- Evaluaciones\n"
            "- Ejercicios prácticos\n"
            "- PDF"
        )

        actualizar_menu(self)

    # ======================================
    # EJECUTAR
    # ======================================

    def ejecutar(self):

        self.mainloop()


# ======================================
# INICIO
# ======================================

if __name__ == "__main__":

    app = App()

    app.ejecutar()