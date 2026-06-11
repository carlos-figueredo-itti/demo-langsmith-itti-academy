"""
API principal para la demo de LangSmith con Gemini.
Soporta modo "gemini" (modelo real) y modo "mock" (respuestas simuladas).
Integra LangSmith Hub para manejo de prompts con prioridad sobre el frontend.
Sirve el frontend estatico desde la raiz (un solo servicio = un solo tunnel ngrok).
"""

import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langsmith import traceable, Client

load_dotenv()

app = FastAPI(
    title="Demo LangSmith - ITTI Academy",
    description="API para demostrar LangSmith con Gemini y respuestas mockeadas",
    version="1.0.0",
)

# CORS para permitir requests desde cualquier origen
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ruta al frontend estatico (en Docker se copia a /app/frontend)
FRONTEND_DIR = Path(os.getenv("FRONTEND_DIR", str(Path(__file__).parent.parent / "frontend")))


# Modelo de request/response
class ChatRequest(BaseModel):
    message: str
    mode: str = None  # "gemini" o "mock", si no se envia usa el .env
    system_prompt: str = None  # Prompt del sistema personalizable en tiempo real

class ChatResponse(BaseModel):
    response: str
    mode: str
    model: str
    system_prompt: str
    prompt_source: str  # "hub", "frontend" o "default"


# Respuestas mockeadas para simular sin gastar tokens
MOCK_RESPONSES = [
    "Esa es una excelente pregunta! Dejame pensar... La respuesta corta es que depende del contexto, pero en general te recomiendo empezar con algo simple e ir iterando.",
    "Interesante! Desde mi perspectiva como modelo de lenguaje, puedo decirte que hay varias formas de abordar esto. La mas comun es usar un enfoque paso a paso.",
    "Buena pregunta! En el mundo de la IA, esto se relaciona con como los modelos procesan la informacion. Te lo explico de forma simple...",
    "Claro que si! Esto es algo que muchos desarrolladores se preguntan. La clave esta en entender los fundamentos antes de saltar a la implementacion.",
    "Me encanta esa pregunta! La respuesta involucra varios conceptos: procesamiento de lenguaje natural, embeddings y un poco de magia matematica.",
    "Perfecto, te puedo ayudar con eso. Primero, es importante entender que los LLMs funcionan prediciendo el siguiente token mas probable en una secuencia.",
    "Eso es fundamental! Para entenderlo bien, pensalo como una cadena de transformaciones donde cada paso agrega contexto y precision a la respuesta final.",
]


# Prompt del sistema por defecto
DEFAULT_SYSTEM_PROMPT = "Sos un asistente de IA amigable y util. Responde en espanol de forma clara y concisa."

# Nombre del prompt en LangSmith Hub (configurable via .env)
HUB_PROMPT_NAME = os.getenv("LANGSMITH_HUB_PROMPT", "")


@traceable(name="obtener_prompt_hub")
def get_hub_prompt() -> str | None:
    """
    Intenta obtener el system prompt desde LangSmith Hub.
    Retorna None si no esta configurado o falla.
    """
    if not HUB_PROMPT_NAME:
        return None

    try:
        client = Client()
        prompt = client.pull_prompt(HUB_PROMPT_NAME)
        # Extraer el contenido del system message del prompt
        messages = prompt.invoke({}).to_messages()
        for msg in messages:
            if msg.type == "system":
                return msg.content
        # Si no tiene system message, usar el primer mensaje como system
        if messages:
            return messages[0].content
        return None
    except Exception as e:
        print(f"[WARN] No se pudo obtener prompt de Hub ({HUB_PROMPT_NAME}): {e}")
        return None


@traceable(name="resolver_system_prompt")
def resolve_system_prompt(frontend_prompt: str | None) -> tuple[str, str]:
    """
    Resuelve el system prompt con la siguiente prioridad:
    1. LangSmith Hub (maxima prioridad - control remoto)
    2. Frontend (lo que envia el usuario desde la UI)
    3. Default (fallback hardcodeado)

    Retorna (prompt, source) donde source indica de donde vino.
    """
    # Prioridad 1: LangSmith Hub
    hub_prompt = get_hub_prompt()
    if hub_prompt:
        return hub_prompt, "hub"

    # Prioridad 2: Frontend
    if frontend_prompt:
        return frontend_prompt, "frontend"

    # Prioridad 3: Default
    return DEFAULT_SYSTEM_PROMPT, "default"


@traceable(name="generar_respuesta_mock")
async def generate_mock_response(message: str, system_prompt: str) -> str:
    """Genera una respuesta mockeada con delay aleatorio para simular latencia real."""
    delay = random.uniform(0.5, 2.0)
    await asyncio.sleep(delay)
    response = random.choice(MOCK_RESPONSES)
    return response


@traceable(name="generar_respuesta_gemini")
async def generate_gemini_response(message: str, system_prompt: str) -> str:
    """Genera una respuesta usando Gemini 2.5 Flash via LangChain."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "tu-api-key-de-gemini":
        raise HTTPException(
            status_code=500,
            detail="GOOGLE_API_KEY no configurada. Obtene una gratis en https://aistudio.google.com/app/apikey"
        )

    # Configurar el modelo Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.7,
    )

    # Crear el prompt template con el system prompt dinamico
    prompt = ChatPromptTemplate.from_messages([
        ("system", "{system_prompt}"),
        ("human", "{message}"),
    ])

    # Crear y ejecutar la chain
    chain = prompt | llm
    result = await chain.ainvoke({"message": message, "system_prompt": system_prompt})

    return result.content


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Endpoint principal de chat. Usa Gemini o mock segun configuracion."""
    mode = request.mode or os.getenv("MODE", "mock")

    # Resolver el system prompt (Hub tiene prioridad)
    system_prompt, prompt_source = resolve_system_prompt(request.system_prompt)

    if mode == "gemini":
        response = await generate_gemini_response(request.message, system_prompt)
        model = "gemini-2.5-flash"
    elif mode == "mock":
        response = await generate_mock_response(request.message, system_prompt)
        model = "mock-model"
    else:
        raise HTTPException(status_code=400, detail=f"Modo '{mode}' no soportado. Usa 'gemini' o 'mock'.")

    return ChatResponse(
        response=response,
        mode=mode,
        model=model,
        system_prompt=system_prompt,
        prompt_source=prompt_source,
    )


@app.get("/health")
async def health():
    """Health check del servicio."""
    return {
        "status": "ok",
        "mode": os.getenv("MODE", "mock"),
        "langsmith_enabled": os.getenv("LANGCHAIN_TRACING_V2", "false") == "true",
        "langsmith_project": os.getenv("LANGCHAIN_PROJECT", "default"),
        "hub_prompt": HUB_PROMPT_NAME or "(no configurado)",
    }


# --- Servir frontend estatico ---
# Esto va al final para que las rutas de la API tengan prioridad

@app.get("/")
async def serve_frontend():
    """Sirve el index.html del frontend."""
    index_path = FRONTEND_DIR / "index.html"
    if index_path.exists():
        return FileResponse(str(index_path))
    return {
        "message": "Demo LangSmith - ITTI Academy",
        "docs": "/docs",
        "health": "/health",
        "nota": "Frontend no encontrado. Verifica que FRONTEND_DIR apunte correctamente.",
    }
