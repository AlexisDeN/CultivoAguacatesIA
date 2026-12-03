# 🥑 Sistema Experto con IA — Diagnóstico y Gestión de Cultivos de Aguacate

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-2B5B84?style=for-the-badge)
![Groq API](https://img.shields.io/badge/AI-Groq_LLM_API-F55036?style=for-the-badge)

Aplicación de escritorio inteligente diseñada para asistir a productores y técnicos agrícolas en el diagnóstico de plagas, enfermedades y manejo agronómico de cultivos de aguacate. Combina una base de conocimiento estructurada en árboles de decisión (`JSON`) con modelos de lenguaje de alta velocidad mediante la **API de Groq** para generar recomendaciones contextualizadas y accionables.

---

## 🚀 Características Principales

* **Diagnóstico Híbrido (Reglas + IA Generativa):** Recorre nodos de síntomas estructurados en `aguacate.json` y complementa el diagnóstico con análisis generativo en tiempo real a través de Groq.
* **Interfaz Gráfica Moderna:** Desarrollada con **CustomTkinter** en modo oscuro (*dark mode*), optimizada para una navegación intuitiva entre síntomas, causas y tratamientos.
* **Arquitectura Modular:** Separación clara entre la interfaz de escritorio (`Interfaz.py`), la lógica de exploración de nodos y prompts (`Prompt.py`), y el módulo web (`App_Web.py`).
* **Gestión Segura de Credenciales:** Configuración aislada mediante variables de entorno (`python-dotenv`) y plantilla `.env.example` para proteger claves de API.

---

## 🛠️ Stack Tecnológico

* **Lenguaje:** Python 3.12
* **Interfaz de Usuario (GUI):** CustomTkinter
* **Inteligencia Artificial:** Groq Python SDK
* **Persistencia / Base de Conocimiento:** JSON (estructura jerárquica de nodos)
* **Seguridad y Configuración:** `python-dotenv`

---

## 📂 Estructura del Proyecto

```text
CultivoAguacatesIA/
├── aguacates/
│   ├── Interfaz.py          # Aplicación principal de escritorio (GUI CustomTkinter)
│   └── aguacates/
│       ├── App_Web.py       # Interfaz / módulo de despliegue web
│       ├── Prompt.py        # Motor de recorrido del árbol y conexión con Groq
│       └── aguacate.json    # Base de conocimiento (árbol de decisiones de síntomas)
├── .env.example             # Plantilla de variables de entorno requeridas
├── .gitignore               # Exclusión de entornos virtuales y secretos (.env)
└── requirements.txt         # Dependencias del proyecto