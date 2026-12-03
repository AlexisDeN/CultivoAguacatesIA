import streamlit as st
import json
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# Configuración visual
st.set_page_config(page_title="Asistente Agrónomo Caucano", page_icon="🥑", layout="centered")

# Estilo para botones en columnas y colores
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 12px; height: 4em; background-color: #2e7d32; color: white; font-weight: bold; border: 2px solid #1b5e20; }
    .stButton>button:hover { background-color: #1b5e20; border: 2px solid #ffffff; }
    .stInfo { border-left: 6px solid #2e7d32; background-color: #f1f8e9; color: #1b5e20; font-size: 18px; }
    </style>
    """, unsafe_allow_html=True)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

if 'nodo_actual' not in st.session_state:
    try:
        with open("aguacate.json", encoding="utf-8") as f:
            st.session_state.arbol = json.load(f)
            st.session_state.nodo_actual = st.session_state.arbol
            st.session_state.historial = []
    except FileNotFoundError:
        st.error("❌ Error: No se encontró el archivo 'aguacate.json'.")

def avanzar(hijo):
    st.session_state.historial.append(hijo['valor'])
    st.session_state.nodo_actual = hijo

def reiniciar():
    st.session_state.nodo_actual = st.session_state.arbol
    st.session_state.historial = []

# --- Interfaz ---
st.title("👨‍🌾 Sistema de Diagnóstico - Aguacate")
st.write("---")

nodo = st.session_state.nodo_actual
hijos = nodo.get("hijos", [])

if st.session_state.historial:
    st.caption("📍 Progreso: " + " ➔ ".join(st.session_state.historial))

if hijos:
    st.info(f"🔍 **Pregunta:** {nodo['valor']}")
    st.write("### Seleccione una opción:")
    
    # --- AQUÍ ESTÁ EL CAMBIO A COLUMNAS ---
    # Creamos tantas columnas como hijos tenga el nodo
    cols = st.columns(len(hijos))
    
    for i, hijo in enumerate(hijos):
        with cols[i]: # Colocamos cada botón en su respectiva columna
            if st.button(hijo['valor'], key=f"btn_{i}_{hijo['valor']}"):
                avanzar(hijo)
                st.rerun()
else:
    # FASE DE DIAGNÓSTICO FINAL
    diag = nodo.get("diagnostico", "Problema identificado")
    st.success(f"🎯 **Resultado:** {diag}")
    
    with st.spinner("Generando recomendaciones detalladas para la finca..."):
        tratamientos = nodo.get("tratamiento", [])
        prompt = f"""
        Eres un ingeniero agrónomo en el Cauca. 
        Diagnóstico: {diag}. 
        Tratamientos: {', '.join(tratamientos)}.
        Explica al agricultor qué hacer de forma sencilla y clara.
        """
        try:
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "system", "content": "Agrónomo caucano experto."},
                          {"role": "user", "content": prompt}]
            )
            st.subheader("📝 Plan de Manejo")
            st.markdown(completion.choices[0].message.content)
        except Exception as e:
            st.error(f"Error IA: {e}")

st.divider()
if st.button("🔄 Reiniciar Diagnóstico", type="secondary"):
    reiniciar()
    st.rerun()
