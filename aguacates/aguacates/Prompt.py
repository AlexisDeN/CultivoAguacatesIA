import json
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def explorar():
    try:
        with open("aguacate.json", encoding="utf-8") as f:
            nodo = json.load(f)
    except FileNotFoundError:
        print("Error: No se encontró el archivo")
        return

    while True:
        print(f"\n{nodo['valor']}")
        hijos = nodo.get("hijos", [])

        # Si es nodo final (ya tiene diagnóstico)
        if not hijos:
            diagnostico = nodo.get("valor", "")
            tratamiento = nodo.get("tratamiento", [])

            prompt = f"""
            Eres un asistente agrónomo.

            Diagnóstico: {diagnostico}

            Tratamientos recomendados:
            {', '.join(tratamiento)}

            Explica al agricultor de forma clara:
            - Qué problema tiene
            - Cómo solucionarlo paso a paso
            """

            print("\n[IA] Generando recomendación...")

            try:
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "system",
                            "content": "Eres un experto agrónomo. Responde claro, práctico y breve."
                        },
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.4
                )

                print("\n--- Recomendación ---")
                print(completion.choices[0].message.content)

            except Exception as e:
                print(f"Error con Groq: {e}")

            break

        # Mostrar opciones
        print("\nSeleccione el síntoma:")
        for i, h in enumerate(hijos, 1):
            print(f"{i}. {h['valor']}")

        while True:
            idx = input("Número > ")
            if idx.isdigit() and 1 <= int(idx) <= len(hijos):
                nodo = hijos[int(idx) - 1]
                break
            print("Opción inválida.")

if __name__ == "__main__":
    explorar()