import ollama


# ======================================
# EXPLICACIÓN
# ======================================

def generar_explicacion(tema, contexto):

    prompt = f"""
Explica el tema {tema}
para un estudiante universitario.

Contexto:
{' > '.join(contexto)}

Incluye:
- definición
- ejemplo
- puntos importantes para parcial
"""

    try:

        response = ollama.chat(

            model="llama3.2:3b",

            messages=[

                {
                    "role": "system",
                    "content":
                    "Eres un tutor universitario."
                },

                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:

        return f"Error:\n{e}"


# ======================================
# EVALUACIÓN
# ======================================

def generar_evaluacion(camino):

    temas = ", ".join(camino)

    prompt = f"""
Genera una evaluación tipo parcial.

Temas:
{temas}

Debe incluir:

1. 5 preguntas teóricas
2. 2 preguntas análisis
3. 1 ejercicio práctico

Luego:

=== RESPUESTAS ===

Con respuestas completas.
No dejes espacios vacíos.
"""

    try:

        response = ollama.chat(

            model="llama3.2:3b",

            messages=[

                {
                    "role": "system",
                    "content":
                    "Eres un profesor universitario."
                },

                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:

        return f"Error:\n{e}"