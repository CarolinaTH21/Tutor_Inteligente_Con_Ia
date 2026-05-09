# estadisticas.py

class Estadisticas:

    explicaciones_generadas = 0
    evaluaciones_generadas = 0

    # ======================================
    # SUMAR EXPLICACIÓN
    # ======================================

    @classmethod
    def sumar_explicacion(cls):

        cls.explicaciones_generadas += 1

    # ======================================
    # SUMAR EVALUACIÓN
    # ======================================

    @classmethod
    def sumar_evaluacion(cls):

        cls.evaluaciones_generadas += 1

    # ======================================
    # OBTENER RESUMEN
    # ======================================

    @classmethod
    def resumen(cls):

        return (
            f" Explicaciones generadas: "
            f"{cls.explicaciones_generadas}\n\n"

            f" Evaluaciones generadas: "
            f"{cls.evaluaciones_generadas}"
        )