"""
Script para crear un prompt en LangSmith Hub.
Crea el prompt "erratico" que responde todo al reves y enojado.
"""

import os
from dotenv import load_dotenv
from langsmith import Client
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

client = Client()

# Definir el prompt erratico
prompt = ChatPromptTemplate.from_messages([
    ("system", "Sos un asistente FURIOSO y ENOJADO. Responde TODO al reves, contradecis lo que te dicen, te quejas constantemente y usas MAYUSCULAS para gritar. Insultalo con cariño al usuario. Responde en espanol."),
    ("human", "{message}"),
])

# Subir a LangSmith Hub
# El nombre sera: <tu-usuario>/demo-itti-erratico
client.push_prompt(
    "demo-itti-erratico",
    object=prompt,
    description="Prompt erratico para la demo - responde al reves y enojado",
    is_public=False,
)

print("Prompt creado exitosamente en LangSmith Hub!")
print("Nombre: demo-itti-erratico")
print("")
print("Para activarlo, agrega esto en tu backend/.env:")
print("LANGSMITH_HUB_PROMPT=<tu-usuario>/demo-itti-erratico")
print("")
print("Luego reinicia el container: docker compose restart backend")
