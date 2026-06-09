"""
Script de evaluaciones con LangSmith.
Demuestra como crear datasets y correr evaluaciones sobre las respuestas del modelo.
"""

import os
from dotenv import load_dotenv
from langsmith import Client
from langsmith.evaluation import evaluate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Cliente de LangSmith
client = Client()

# Dataset de ejemplo para la evaluacion
EVALUATION_EXAMPLES = [
    {
        "input": "Que es un LLM?",
        "expected": "Un LLM es un modelo de lenguaje grande entrenado con grandes cantidades de texto.",
    },
    {
        "input": "Para que sirve LangSmith?",
        "expected": "LangSmith sirve para monitorear, evaluar y debuggear aplicaciones de LLM.",
    },
    {
        "input": "Que es LangChain?",
        "expected": "LangChain es un framework para construir aplicaciones con modelos de lenguaje.",
    },
    {
        "input": "Que es un prompt?",
        "expected": "Un prompt es la instruccion o texto que le envias a un modelo de IA para obtener una respuesta.",
    },
    {
        "input": "Que es el tracing en LangSmith?",
        "expected": "El tracing en LangSmith permite ver paso a paso como se ejecuta una chain o agente.",
    },
]


def create_dataset():
    """Crea un dataset en LangSmith para las evaluaciones."""
    dataset_name = "demo-itti-qa-dataset"
    
    # Verificar si ya existe
    datasets = list(client.list_datasets(dataset_name=dataset_name))
    if datasets:
        print(f"Dataset '{dataset_name}' ya existe. Usando el existente.")
        return datasets[0]
    
    # Crear dataset nuevo
    dataset = client.create_dataset(
        dataset_name=dataset_name,
        description="Dataset de preguntas y respuestas esperadas para la demo de ITTI Academy",
    )
    
    # Agregar ejemplos
    for example in EVALUATION_EXAMPLES:
        client.create_example(
            inputs={"question": example["input"]},
            outputs={"answer": example["expected"]},
            dataset_id=dataset.id,
        )
    
    print(f"Dataset '{dataset_name}' creado con {len(EVALUATION_EXAMPLES)} ejemplos.")
    return dataset


def get_llm_chain():
    """Retorna la chain de Gemini configurada."""
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.7,
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Sos un asistente de IA experto en tecnologia. Responde en espanol de forma clara y concisa en maximo 2 oraciones."),
        ("human", "{question}"),
    ])
    
    return prompt | llm


# --- Evaluadores personalizados ---

def relevance_evaluator(run, example) -> dict:
    """Evalua si la respuesta es relevante a la pregunta."""
    prediction = run.outputs.get("output", "")
    input_question = example.inputs.get("question", "")
    
    # Evaluacion simple: verificar que la respuesta no este vacia
    # y que tenga alguna relacion con palabras clave de la pregunta
    keywords = input_question.lower().split()
    relevant_words = sum(1 for word in keywords if word in prediction.lower())
    
    score = min(relevant_words / max(len(keywords), 1), 1.0)
    
    return {
        "key": "relevancia",
        "score": score,
        "comment": f"Encontradas {relevant_words}/{len(keywords)} palabras clave en la respuesta",
    }


def length_evaluator(run, example) -> dict:
    """Evalua si la respuesta tiene una longitud adecuada."""
    prediction = run.outputs.get("output", "")
    
    word_count = len(prediction.split())
    
    # Penalizar respuestas muy cortas (< 5 palabras) o muy largas (> 100 palabras)
    if word_count < 5:
        score = 0.2
    elif word_count > 100:
        score = 0.6
    else:
        score = 1.0
    
    return {
        "key": "longitud_adecuada",
        "score": score,
        "comment": f"Respuesta con {word_count} palabras",
    }


def run_evaluation():
    """Ejecuta la evaluacion completa."""
    print("=" * 50)
    print("DEMO: Evaluaciones con LangSmith")
    print("=" * 50)
    
    # Paso 1: Crear dataset
    print("\n1. Creando dataset de evaluacion...")
    dataset = create_dataset()
    
    # Paso 2: Definir la funcion target
    chain = get_llm_chain()
    
    def predict(inputs: dict) -> dict:
        """Funcion que sera evaluada."""
        result = chain.invoke({"question": inputs["question"]})
        return {"output": result.content}
    
    # Paso 3: Correr evaluacion
    print("\n2. Ejecutando evaluacion...")
    print("   (Los resultados se veran en LangSmith)")
    
    results = evaluate(
        predict,
        data="demo-itti-qa-dataset",
        evaluators=[relevance_evaluator, length_evaluator],
        experiment_prefix="demo-itti-eval",
        metadata={"version": "1.0", "model": "gemini-2.5-flash"},
    )
    
    print("\n3. Evaluacion completada!")
    print(f"   Revisa los resultados en: https://smith.langchain.com")
    print(f"   Proyecto: {os.getenv('LANGCHAIN_PROJECT', 'default')}")
    print("=" * 50)
    
    return results


if __name__ == "__main__":
    run_evaluation()
