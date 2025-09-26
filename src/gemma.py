import requests
import os

# Base URL & model tetap sesuai config kamu
OLLAMA_BASE_URL = "https://ollama.elginbrian.com"
MODEL_NAME = "gemma"

def ask_gemma(prompt: str, timeout=60) -> str:
    """
    Kirim prompt ke Ollama Gemma dan kembalikan respon text.
    """
    try:
        r = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={"model": MODEL_NAME, "prompt": prompt, "stream": False},
            timeout=timeout
        )
        r.raise_for_status()
        data = r.json()
        # Ollama biasanya return {"response": "...", "done": true}
        return data.get("response", "") or data.get("text", "")
    except Exception as e:
        print("[Gemma] error:", e)
        return ""
