# exportador_pdf.py

from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


# ======================================
# EXPORTAR PDF
# ======================================

def exportar_pdf(texto, camino):

    # FECHA AUTOMÁTICA DEL MOMENTO

    fecha_actual = datetime.now().strftime(
        "%d/%m/%Y %H:%M"
    )

    # NOMBRE DEL ARCHIVO

    nombre_pdf = (
        f"evaluacion_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

    # CREAR PDF

    doc = SimpleDocTemplate(nombre_pdf)

    estilos = getSampleStyleSheet()

    elementos = []

    # ==================================
    # TÍTULO
    # ==================================

    titulo = Paragraph(

        "<b>Tutor Inteligente con IA</b>",

        estilos["Title"]
    )

    elementos.append(titulo)

    elementos.append(Spacer(1, 20))

    # ==================================
    # FECHA
    # ==================================

    fecha = Paragraph(

        f"<b>Fecha:</b> {fecha_actual}",

        estilos["BodyText"]
    )

    elementos.append(fecha)

    elementos.append(Spacer(1, 12))

    # ==================================
    # RUTA
    # ==================================

    ruta = " > ".join(camino)

    texto_ruta = Paragraph(

        f"<b>Ruta estudiada:</b> {ruta}",

        estilos["BodyText"]
    )

    elementos.append(texto_ruta)

    elementos.append(Spacer(1, 20))

    # ==================================
    # CONTENIDO
    # ==================================

    contenido = Paragraph(

        texto.replace("\n", "<br/>"),

        estilos["BodyText"]
    )

    elementos.append(contenido)

    # ==================================
    # CREAR PDF
    # ==================================

    doc.build(elementos)

    return nombre_pdf