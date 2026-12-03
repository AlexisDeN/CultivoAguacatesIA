import json
import customtkinter as ctk
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Configuración estética
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class AguacateApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema Experto - Diagnóstico de Aguacates")
        self.geometry("900x750")
        
        # Cliente Groq
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        
        # --- Layout ---
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # 1. Encabezado
        self.header = ctk.CTkFrame(self, height=80, fg_color="#2d5a27")
        self.header.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        self.title_label = ctk.CTkLabel(self.header, text="🌳 Consultor Agrónomo Inteligente", 
                                        font=("Segoe UI", 24, "bold"), text_color="white")
        self.title_label.pack(pady=20)

        # 2. Área de Chat (Visualización de recomendaciones)
        self.chat_display = ctk.CTkTextbox(self, font=("Segoe UI", 15), state="disabled", wrap="word", border_width=2)
        self.chat_display.grid(row=1, column=0, padx=20, pady=(10, 0), sticky="nsew")

        # 3. Panel de Opciones (Botones de Síntomas)
        self.options_frame = ctk.CTkFrame(self, height=220, fg_color="transparent")
        self.options_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        
        self.label_instruccion = ctk.CTkLabel(self.options_frame, text="Identifique el síntoma o característica:", font=("Segoe UI", 16, "bold"))
        self.label_instruccion.pack(pady=5)

        # Contenedor con scroll para botones (por si hay muchos síntomas)
        self.container_botones = ctk.CTkScrollableFrame(self.options_frame, height=120, orientation="horizontal")
        self.container_botones.pack(fill="x", padx=10, pady=10)

        # 4. Pie de página (Botón Reiniciar)
        self.btn_reset = ctk.CTkButton(self, text="🔄 Reiniciar Diagnóstico", fg_color="#8d2b2b", hover_color="#6d1b1b",
                                       font=("Segoe UI", 13, "bold"), command=self.reset_diagnostico)
        self.btn_reset.grid(row=3, column=0, pady=(0, 20))

        # Cargar datos e iniciar el recorrido
        self.cargar_datos()
        self.mostrar_nodo()

    def cargar_datos(self):
        """Intenta cargar el JSON desde la ruta actual o la carpeta aguacates"""
        nombres_archivo = ["aguacate.json", "aguacates/aguacate.json"]
        self.arbol_completo = None
        
        for nombre in nombres_archivo:
            try:
                with open(nombre, encoding="utf-8") as f:
                    self.arbol_completo = json.load(f)
                    self.nodo_actual = self.arbol_completo
                    break
            except FileNotFoundError:
                continue
        
        if self.arbol_completo is None:
            self.insertar_mensaje("Sistema", "❌ Error: No se encontró 'aguacate.json'. Verifica que el archivo esté en la carpeta.", "#ff5555")

    def insertar_mensaje(self, emisor, mensaje, color="#ffffff"):
        """Inserta texto en el chat con colores sin romper el escalado de fuentes"""
        self.chat_display.configure(state="normal")
        
        # Etiqueta del emisor (con color)
        self.chat_display.insert("end", f"\n{emisor}: ", emisor)
        # Cuerpo del mensaje
        self.chat_display.insert("end", f"{mensaje}\n")
        
        # Configurar color del tag del emisor
        self.chat_display.tag_config(emisor, foreground=color)
        
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end") # Auto-scroll hacia abajo

    def mostrar_nodo(self):
        """Actualiza la interfaz según el nodo actual del árbol"""
        if not self.arbol_completo: return

        # Limpiar botones anteriores
        for widget in self.container_botones.winfo_children():
            widget.destroy()

        valor = self.nodo_actual.get("valor")
        hijos = self.nodo_actual.get("hijos", [])

        self.insertar_mensaje("Sistema", f"Evaluando: {valor}", "#2ecc71")

        if hijos:
            for hijo in hijos:
                btn = ctk.CTkButton(self.container_botones, text=hijo["valor"], 
                                   fg_color="#3e7e38", hover_color="#2d5a27",
                                   font=("Segoe UI", 13),
                                   command=lambda h=hijo: self.seleccionar_hijo(h))
                btn.pack(side="left", padx=10, pady=5)
        else:
            # Es un nodo hoja, llamar a la IA de Groq
            self.generar_ia()

    def seleccionar_hijo(self, nuevo_nodo):
        """Al hacer clic en un botón de síntoma"""
        self.insertar_mensaje("Usuario", f"Elegido: {nuevo_nodo['valor']}", "#3498db")
        self.nodo_actual = nuevo_nodo
        self.mostrar_nodo()

    def generar_ia(self):
        """Consulta a Groq usando los datos del nodo final"""
        self.insertar_mensaje("IA", "Analizando diagnóstico y generando recomendación experta...", "#f1c40f")
        self.update()

        diagnostico = self.nodo_actual.get("valor")
        tratamiento = self.nodo_actual.get("tratamiento", [])
        
        prompt = f"""
        Eres un experto agrónomo. 
        Diagnóstico: {diagnostico}
        Tratamientos predefinidos: {', '.join(tratamiento)}
        
        Explica al agricultor de forma clara y profesional:
        1. Qué significa este problema.
        2. Pasos exactos para solucionarlo.
        3. Recomendaciones preventivas.
        """

        try:
            completion = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "Responde como un experto agrónomo práctico. Usa lenguaje claro."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.4
            )
            respuesta = completion.choices[0].message.content
            self.insertar_mensaje("IA - Recomendación", respuesta, "#f1c40f")
        except Exception as e:
            self.insertar_mensaje("Error", f"No se pudo conectar con Groq: {str(e)}", "#e74c3c")

    def reset_diagnostico(self):
        """Limpia el chat y vuelve al inicio del árbol"""
        self.chat_display.configure(state="normal")
        self.chat_display.delete("1.0", "end")
        self.chat_display.configure(state="disabled")
        self.nodo_actual = self.arbol_completo
        self.mostrar_nodo()

if __name__ == "__main__":
    app = AguacateApp()
    app.mainloop()
