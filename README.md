# Demo LangSmith - ITTI Academy

Demo interactiva para ensenar LangSmith, integrando un modelo de IA (Gemini 2.5 Flash) con tracing y evaluaciones.

## Que incluye esta demo?

- **API Backend** (FastAPI + Python): Chat con Gemini o respuestas mockeadas
- **Frontend** (HTML + Tailwind): Interface de chat moderna servida desde el mismo backend
- **LangSmith Tracing**: Todas las interacciones se registran automaticamente
- **Evaluaciones**: Script para crear datasets y correr evaluaciones en LangSmith
- **Un solo servicio**: Frontend y backend corren en el mismo puerto (ideal para ngrok)

## Quick Start (Docker)

```bash
# 1. Copiar y configurar variables de entorno
cp backend/.env.example backend/.env
# Edita backend/.env con tus API keys

# 2. Levantar todo con Docker Compose
docker compose up --build

# 3. Abrir en el navegador
# App completa (frontend + API): http://localhost:8000
# Documentacion API: http://localhost:8000/docs
```

## Publicar con ngrok (gratis - para que los alumnos accedan)

Con ngrok podes exponer tu app local a internet con un solo comando.
Como el frontend se sirve desde el mismo backend, solo necesitas **un tunnel**.

### Pasos:

```bash
# 1. Instalar ngrok (si no lo tenes)
brew install ngrok   # macOS
# O descargar de https://ngrok.com/download

# 2. Crear cuenta gratis en https://ngrok.com y configurar token
ngrok config add-authtoken TU_TOKEN_DE_NGROK

# 3. Levantar la app
docker compose up --build

# 4. En otra terminal, exponer con ngrok
ngrok http 8000
```

Ngrok te da una URL publica tipo `https://abc123.ngrok-free.app`. Compartis esa URL con los alumnos y listo, pueden usar la demo desde cualquier lugar.

> **Nota**: La URL cambia cada vez que reinicias ngrok (plan gratis). Si necesitas URL fija, ngrok tiene plan pago o podes usar un dominio custom gratis con `ngrok http --url=tu-subdominio.ngrok-free.app 8000`.

### Correr Evaluaciones

```bash
docker compose exec app python evaluations.py
```

## Correr sin Docker (desarrollo local)

```bash
# 1. Instalar dependencias
cd backend
pip install -r requirements.txt

# 2. Copiar variables de entorno
cp .env.example .env
# Edita .env con tus API keys

# 3. Correr el servidor (sirve frontend + API)
uvicorn main:app --reload --port 8000

# 4. Abrir http://localhost:8000
```

## Variables de entorno

| Variable | Requerida | Descripcion |
|----------|-----------|-------------|
| `GOOGLE_API_KEY` | Solo en modo gemini | API key de Google Gemini (gratis) |
| `LANGCHAIN_TRACING_V2` | Si | Habilita el tracing en LangSmith (`true`) |
| `LANGCHAIN_API_KEY` | Si | API key de LangSmith |
| `LANGCHAIN_PROJECT` | Si | Nombre del proyecto en LangSmith |
| `MODE` | No | `mock` (default) o `gemini` |
| `LANGSMITH_HUB_PROMPT` | No | Prompt remoto de LangSmith Hub (ej: `cafiguered/demo-itti-chat`) |
| `FRONTEND_DIR` | No | Ruta al frontend. En Docker se configura automaticamente |

## Modos de operacion

| Modo | Descripcion | Necesita GOOGLE_API_KEY? |
|------|-------------|--------------------------|
| `mock` | Respuestas simuladas con delay aleatorio | No |
| `gemini` | Respuestas reales de Gemini 2.5 Flash | Si (gratis) |

Ambos modos registran traces en LangSmith.

## API Keys necesarias

| Servicio | URL | Costo |
|----------|-----|-------|
| LangSmith | https://smith.langchain.com | Gratis (tier developer) |
| Google Gemini | https://aistudio.google.com/app/apikey | Gratis (15 req/min) |
| ngrok | https://ngrok.com | Gratis (URL dinamica) |

## Estructura del proyecto

```
demo-langsmith-itti-academy/
├── backend/
│   ├── main.py              # API FastAPI + sirve frontend
│   ├── evaluations.py       # Script de evaluaciones
│   ├── create_hub_prompt.py # Crear prompt en LangSmith Hub
│   ├── requirements.txt     # Dependencias Python
│   ├── Dockerfile           # Imagen Docker
│   ├── .env.example         # Template de variables de entorno
│   └── .env                 # Variables de entorno (no se sube a git)
├── frontend/
│   └── index.html           # UI del chat (vanilla + Tailwind)
├── docs/
│   ├── guion-demo.md        # Guion para presentar la demo
│   └── setup-guide.md       # Guia detallada de setup
├── docker-compose.yml       # Un solo servicio (backend + frontend)
├── .gitignore
├── README.md                # Este archivo
└── CHANGELOG.md             # Historial de cambios
```

## Arquitectura

```
                    ngrok (un solo tunnel)
                         |
                         v
            +------------------------+
            |     FastAPI :8000      |
            |                        |
            |  GET /  -> index.html  |
            |  POST /chat -> API     |
            |  GET /health -> status |
            |  GET /docs -> swagger  |
            +------------------------+
                         |
              +----------+----------+
              |                     |
        LangSmith              Gemini API
        (tracing)              (respuestas)
```

## Que vamos a aprender?

1. **Tracing**: Como LangSmith registra cada paso de una chain
2. **Debugging**: Como ver los inputs/outputs de cada componente
3. **Evaluaciones**: Como crear datasets y evaluar la calidad de respuestas
4. **Monitoreo**: Como ver metricas de latencia, tokens y errores
5. **Prompts Hub**: Como manejar prompts de forma remota y centralizada

## Documentacion adicional

- [Guion de la demo](docs/guion-demo.md)
- [Guia de setup detallada](docs/setup-guide.md)
