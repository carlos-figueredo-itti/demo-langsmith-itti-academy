# Demo LangSmith - ITTI Academy

Demo interactiva para ensenar LangSmith, integrando un modelo de IA (Gemini 2.0 Flash) con tracing y evaluaciones.

## Que incluye esta demo?

- **API Backend** (FastAPI + Python): Chat con Gemini o respuestas mockeadas
- **Frontend** (HTML + Tailwind): Interface de chat moderna y facil de usar
- **LangSmith Tracing**: Todas las interacciones se registran automaticamente
- **Evaluaciones**: Script para crear datasets y correr evaluaciones en LangSmith

## Quick Start (Docker)

```bash
# 1. Copiar y configurar variables de entorno
cp backend/.env.example backend/.env
# Edita backend/.env con tus API keys

# 2. Levantar todo con Docker Compose
docker compose up --build

# 3. Abrir en el navegador
# Frontend: http://localhost:3000
# Backend docs: http://localhost:8000/docs
```

### Correr Evaluaciones

```bash
docker compose exec backend python evaluations.py
```



## Modos de operacion

| Modo | Descripcion | Necesita API Key Gemini? |
|------|-------------|--------------------------|
| `mock` | Respuestas simuladas con delay aleatorio | No |
| `gemini` | Respuestas reales de Gemini 2.0 Flash | Si (gratis) |

Ambos modos registran traces en LangSmith.

## API Keys necesarias

| Servicio | URL | Costo |
|----------|-----|-------|
| LangSmith | https://smith.langchain.com | Gratis (tier developer) |
| Google Gemini | https://aistudio.google.com/app/apikey | Gratis (15 req/min) |

## Estructura del proyecto

```
demo-langsmith-itti-academy/
├── backend/
│   ├── main.py              # API FastAPI
│   ├── evaluations.py       # Script de evaluaciones
│   ├── requirements.txt     # Dependencias Python
│   ├── Dockerfile           # Imagen Docker del backend
│   └── .env.example         # Template de variables de entorno
├── frontend/
│   ├── index.html           # UI del chat (vanilla + Tailwind)
│   └── Dockerfile           # Imagen Docker del frontend (nginx)
├── docs/
│   └── setup-guide.md       # Guia detallada de setup
├── docker-compose.yml       # Orquestacion de servicios
├── .gitignore
├── README.md                # Este archivo
└── CHANGELOG.md             # Historial de cambios
```

## Documentacion completa

Ver [docs/setup-guide.md](docs/setup-guide.md) para instrucciones detalladas.

## Que vamos a aprender?

1. **Tracing**: Como LangSmith registra cada paso de una chain
2. **Debugging**: Como ver los inputs/outputs de cada componente
3. **Evaluaciones**: Como crear datasets y evaluar la calidad de respuestas
4. **Monitoreo**: Como ver metricas de latencia, tokens y errores
