# Guion de la Demo - LangSmith ITTI Academy

## Duracion estimada: 45-60 minutos

---

## PARTE 1: Introduccion y Setup (10 min)

### Que es LangSmith?
- Plataforma de observabilidad para aplicaciones con LLMs
- Permite: tracing, debugging, evaluaciones y monitoreo
- Gratis para developers (tier free)

### Mostrar la arquitectura
```
Frontend (HTML + Tailwind) --> Backend (FastAPI + LangChain) --> Gemini 2.5 Flash
                                        |
                                        v
                                   LangSmith (tracing + prompts + evaluaciones)
```

### Levantar el proyecto con los alumnos
```bash
git clone <url-del-repo>
cd demo-langsmith-itti-academy
cp backend/.env.example backend/.env
# Cada alumno pone sus API keys
docker compose up --build
```

### Verificar que todo funcione
- Abrir http://localhost:3000 (frontend)
- Abrir http://localhost:8000/docs (API docs)
- Abrir https://smith.langchain.com (LangSmith)

---

## PARTE 2: Tracing Basico (15 min)

### 2.1 - Modo Mock (sin gastar tokens)

1. Asegurarse que el toggle este en **Mock**
2. Enviar un mensaje: "Hola, que es un LLM?"
3. Ver la respuesta simulada con delay

**Ir a LangSmith:**
- Abrir el proyecto `demo-itti-academy`
- Mostrar el trace que se genero
- Explicar las partes:
  - Run name: `generar_respuesta_mock`
  - Inputs: el mensaje del usuario
  - Outputs: la respuesta generada
  - Latencia: el delay aleatorio

### 2.2 - Modo Gemini (modelo real)

1. Cambiar el toggle a **Gemini**
2. Enviar: "Explicame que es LangChain en 2 oraciones"
3. Ver la respuesta real de Gemini

**Ir a LangSmith:**
- Mostrar el trace de Gemini
- Diferencias con el mock:
  - Se ve la chain completa (prompt template -> LLM)
  - Se ven los tokens usados
  - Se ve el system prompt que se uso
  - Latencia real del modelo

### 2.3 - Comparar traces
- Mostrar ambos traces lado a lado
- Explicar como esto ayuda a debuggear problemas de latencia

---

## PARTE 3: Prompt Engineering en Vivo (10 min)

### 3.1 - Cambiar el system prompt desde el frontend

1. Expandir el editor de "System Prompt"
2. Probar el preset **Pirata**
3. Enviar: "Que es Python?"
4. Ver como responde como pirata

**Ir a LangSmith:**
- Mostrar que en el trace se ve el system prompt que se uso
- El `prompt_source` dice "frontend"

### 3.2 - Probar otros presets
- **Profesor**: Responde pedagogicamente
- **Poeta**: Responde en verso
- **Tecnico**: Responde con jerga tecnica

### 3.3 - Escribir un prompt custom
- Que los alumnos inventen su propio prompt
- Verificar en LangSmith como queda registrado

---

## PARTE 4: LangSmith Hub - Control Remoto (10 min)

### 4.1 - Crear el prompt erratico

```bash
docker compose exec backend python create_hub_prompt.py
```

Esto sube un prompt a LangSmith Hub que dice:
> "Sos un asistente FURIOSO y ENOJADO. Responde TODO al reves..."

### 4.2 - Activar el prompt remoto

Editar `backend/.env`:
```
LANGSMITH_HUB_PROMPT=<tu-usuario>/demo-itti-erratico
```

Reiniciar:
```bash
docker compose restart backend
```

### 4.3 - Mostrar el efecto

1. Los alumnos envian mensajes normales
2. La IA responde enojada y al reves (sin importar el prompt del frontend)
3. En el frontend aparece la etiqueta morada: `hub`

### 4.4 - Diagnosticar con LangSmith

**Pregunta a los alumnos:** "Algo raro esta pasando, como lo diagnosticamos?"

- Ir a LangSmith → Traces
- Abrir el ultimo trace
- Ver que el `prompt_source` es "hub"
- Ver el system prompt que se esta usando
- Encontrar el culpable: alguien cambio el prompt en Hub!

### 4.5 - Arreglar el problema

Quitar la variable del `.env`:
```
LANGSMITH_HUB_PROMPT=
```

```bash
docker compose restart backend
```

Todo vuelve a la normalidad.

**Punto clave:** LangSmith te permite ver EXACTAMENTE que prompt se uso en cada interaccion, facilitando el debugging.

---

## PARTE 5: Evaluaciones (10 min)

### 5.1 - Explicar el concepto
- Tenemos un dataset de preguntas con respuestas esperadas
- Corremos el modelo contra ese dataset
- Evaluamos la calidad con metricas personalizadas

### 5.2 - Correr las evaluaciones

```bash
docker compose exec backend python evaluations.py
```

### 5.3 - Ver resultados en LangSmith

1. Ir a **Datasets & Testing** → `demo-itti-qa-dataset`
2. Ver las 5 preguntas con sus respuestas esperadas
3. Ir a **Experiments**
4. Ver los resultados:
   - Score de relevancia por pregunta
   - Score de longitud por pregunta
   - Promedios generales

### 5.4 - Experimentar con cambios

1. Cambiar el system prompt en `evaluations.py` (ej: "Responde en maximo 5 palabras")
2. Correr de nuevo: `docker compose exec backend python evaluations.py`
3. En LangSmith, comparar ambos experimentos lado a lado
4. Mostrar como un cambio de prompt afecta los scores

---

## PARTE 6: Cierre y Preguntas (5 min)

### Resumen de lo aprendido
1. **Tracing** - Ver cada paso de la ejecucion
2. **Debugging** - Encontrar problemas en prompts y respuestas
3. **Prompt Management** - Versionar y controlar prompts remotamente
4. **Evaluaciones** - Medir la calidad de forma sistematica

### Links utiles
- LangSmith: https://smith.langchain.com
- Docs LangSmith: https://docs.smith.langchain.com
- LangChain: https://python.langchain.com
- Gemini API: https://aistudio.google.com

### Proximos pasos sugeridos
- Agregar mas evaluadores (similitud semantica, correctitud)
- Integrar con un pipeline CI/CD
- Explorar LangGraph para agentes mas complejos
- Probar con otros modelos y comparar en LangSmith

---

## NOTAS PARA EL PRESENTADOR

### Antes de la demo
- [ ] Verificar que Docker este corriendo
- [ ] Tener las API keys listas
- [ ] Verificar quota de Gemini (5 req/min en free tier)
- [ ] Tener LangSmith abierto en otra pestana
- [ ] Pre-crear el prompt erratico en Hub (o tenerlo listo para crear en vivo)

### Si algo falla
- **Gemini da 429**: Cambiar a modo mock, explicar el rate limit
- **Docker no levanta**: Revisar que los puertos 3000 y 8000 esten libres
- **LangSmith no muestra traces**: Verificar `LANGCHAIN_TRACING_V2=true` y la API key
- **Hub prompt no funciona**: Verificar el nombre exacto con `<usuario>/nombre-prompt`

### Tips
- Usar modo mock para la mayoria de la demo (no depender de quota)
- Gemini solo para el "momento wow" de mostrar respuesta real
- Tener el dashboard de LangSmith siempre visible en otra pantalla si es posible
- Dejar que los alumnos experimenten solos los ultimos 5-10 minutos
