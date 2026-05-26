import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "llama3"  # Asegúrate de que sea el nombre correcto de tu modelo en Ollama

def analizar_intencion(comando: str) -> str:
    prompt = f"""
    Eres un analizador de intención. Dado un comando del usuario, responde solo con una palabra que indique la intención:
    - abrir
    - buscar
    - diagnostico
    - chatbot
    - etiquetar
    - codigo
    - otra

    Comando: {comando}
    Intención:
    """

    return _consultar_ollama(prompt).strip().lower()

def obtener_respuesta_logica(comando: str) -> str:
    prompt = f"""
    Eres un asistente virtual llamado System. Responde de forma lógica, útil y clara al siguiente mensaje:
    Usuario: {comando}
    Respuesta:
    """

    return _consultar_ollama(prompt).strip()

def _consultar_ollama(prompt: str) -> str:
    payload = {
        "model": MODELO,
        "prompt": prompt,
        "stream": False
    }

    try:
        res = requests.post(OLLAMA_URL, json=payload)
        res.raise_for_status()
        data = res.json()
        return data.get("response", "")
    except Exception as e:
        return f"[Error al consultar Ollama: {e}]"
