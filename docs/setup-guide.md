# Guia de Setup - Demo LangSmith

## Prerequisitos

- Docker y Docker Compose instalados
- Cuenta en [LangSmith](https://smith.langchain.com) (gratis)
- (Opcional) API Key de Google Gemini (gratis en [AI Studio](https://aistudio.google.com/app/apikey))

## Paso 1: Clonar el repositorio

```bash
git clone <url-del-repo>
cd demo-langsmith-itti-academy
```

## Paso 2: Configurar variables de entorno

```bash
cp backend/.env.example backend/.env
```

Edita el archivo `backend/.env` con tus credenciales:
- `GOOGLE_API_KEY`: Obtene gratis en https://aistudio.google.com/app/apikey
- `LANGCHAIN_API_KEY`: Obtene gratis en https://smith.langchain.com (Settings > API Keys)
- `MODE`: Usa `mock` para empezar sin API key de Gemini

## Paso 3: Levantar todo con Docker Compose

```bash
docker compose up --build
```

Esto levanta:
- **Backend** en http://localhost:8000 (API docs en http://localhost:8000/docs)
- **Frontend** en http://localhost:3000

## Paso 4: Verificar LangSmith

1. Anda a https://smith.langchain.com
2. Busca tu proyecto (por defecto: `demo-itti-academy`)
3. Envia un mensaje desde el frontend
4. Deberia aparecer un trace nuevo en LangSmith

## Paso 5: Correr Evaluaciones (Opcional)

```bash
docker compose exec backend python evaluations.py
```

Esto crea un dataset en LangSmith y corre evaluaciones automaticas.
Necesitas tener configurada la API key de Gemini para este paso.

## Comandos utiles

```bash
# Levantar en background
docker compose up --build -d

# Ver logs
docker compose logs -f

# Parar todo
docker compose down

# Reconstruir solo el backend
docker compose build backend
```

## Troubleshooting

### El frontend muestra "Backend no disponible"
- Verifica que los contenedores esten corriendo: `docker compose ps`
- Verifica los logs: `docker compose logs backend`

### LangSmith no muestra traces
- Verifica que `LANGCHAIN_TRACING_V2=true` en el `backend/.env`
- Verifica que la `LANGCHAIN_API_KEY` sea correcta
- Revisa que el proyecto exista en LangSmith

### Error con Gemini API
- Verifica que la `GOOGLE_API_KEY` sea valida
- El tier gratis tiene limites: 15 requests por minuto
- Usa modo `mock` si no queres gastar quota
