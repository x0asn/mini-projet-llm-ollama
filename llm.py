"""Communication avec Ollama via son API HTTP."""
import json
from typing import Iterator

import requests

import config


class OllamaError(Exception):
    """Erreur de communication avec le serveur Ollama."""


def _post(endpoint: str, payload: dict, stream: bool = False) -> requests.Response:
    try:
        resp = requests.post(
            f"{config.OLLAMA_URL}{endpoint}",
            json=payload,
            stream=stream,
            timeout=config.REQUEST_TIMEOUT,
        )
        resp.raise_for_status()
        return resp
    except requests.exceptions.ConnectionError:
        raise OllamaError(
            "Impossible de se connecter à Ollama. Vérifiez qu'il est lancé (`ollama serve`)."
        )
    except requests.exceptions.Timeout:
        raise OllamaError("Le serveur Ollama a mis trop de temps à répondre.")
    except requests.exceptions.HTTPError as e:
        detail = ""
        try:
            detail = e.response.json().get("error", "")
        except Exception:
            pass
        raise OllamaError(f"Erreur HTTP {e.response.status_code} : {detail or e}")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur de communication : {e}")


def list_models() -> list[str]:
    """Retourne les noms des modèles installés localement."""
    try:
        resp = requests.get(f"{config.OLLAMA_URL}/api/tags", timeout=10)
        resp.raise_for_status()
        return [m["name"] for m in resp.json().get("models", [])]
    except requests.exceptions.RequestException:
        raise OllamaError(
            "Impossible de récupérer la liste des modèles. Ollama est-il lancé ?"
        )


def chat(model: str, messages: list[dict], temperature: float = config.DEFAULT_TEMPERATURE) -> str:
    """Envoie la conversation et retourne la réponse complète."""
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature},
    }
    data = _post("/api/chat", payload).json()
    return data["message"]["content"]


def chat_stream(model: str, messages: list[dict], temperature: float = config.DEFAULT_TEMPERATURE) -> Iterator[str]:
    """Génère la réponse morceau par morceau (streaming)."""
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
    }
    resp = _post("/api/chat", payload, stream=True)
    try:
        for line in resp.iter_lines():
            if not line:
                continue
            chunk = json.loads(line)
            if "error" in chunk:
                raise OllamaError(chunk["error"])
            yield chunk.get("message", {}).get("content", "")
            if chunk.get("done"):
                break
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Connexion interrompue : {e}")


def model_info(model: str) -> dict:
    """Retourne les caractéristiques d'un modèle (/api/show)."""
    return _post("/api/show", {"model": model}).json()
