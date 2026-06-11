# Changelog

## 2026-06-11

### Soporte ngrok (un solo tunnel)
- **Backend sirve frontend**: FastAPI ahora sirve el index.html en la ruta raiz
- **API_URL dinamica**: El frontend usa `window.location.origin` en vez de localhost hardcodeado
- **Docker Compose simplificado**: Un solo servicio en puerto 8000 (backend + frontend)
- **Variable FRONTEND_DIR**: Configurable via .env para apuntar al directorio del frontend
- **README actualizado**: Instrucciones de ngrok para publicar la demo gratis
- **Motivo**: Permitir exponer la demo con un solo tunnel de ngrok para que los alumnos accedan

## 2026-06-08

### Dockerizacion del proyecto
- **Docker Compose**: Orquestacion de backend (FastAPI) y frontend (nginx)
- **Backend Dockerfile**: Imagen basada en Python 3.11-slim con hot-reload
- **Frontend Dockerfile**: Imagen nginx Alpine sirviendo el HTML estatico
- **Motivo**: Facilitar la replicabilidad de la demo para los asistentes

### Creacion inicial del proyecto
- **Backend**: API FastAPI con endpoints /chat y /health
  - Soporte para modo Gemini (modelo real) y modo Mock (respuestas simuladas)
  - Integracion con LangSmith para tracing automatico via decorador @traceable
  - Delay aleatorio en modo mock (0.5 a 2 segundos) para simular latencia real
- **Frontend**: Interface de chat vanilla HTML + Tailwind CSS
  - Toggle para cambiar entre modo Mock y Gemini en tiempo real
  - Indicador de estado de conexion con el backend
  - Animacion de typing mientras se espera la respuesta
  - Diseno responsivo y moderno
- **Evaluaciones**: Script evaluations.py con:
  - Creacion de dataset de QA en LangSmith
  - Evaluadores personalizados (relevancia y longitud)
  - Ejecucion automatica de evaluaciones
- **Documentacion**: README.md y guia de setup detallada
- **Motivo**: Preparacion de demo para ensenar LangSmith en ITTI Academy
