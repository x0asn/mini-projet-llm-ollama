"""Configuration globale de l'assistant."""

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"
REQUEST_TIMEOUT = 120  # secondes
DEFAULT_TEMPERATURE = 0.7

DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant conversationnel intelligent, clair et concis. "
    "Tu réponds en français, sauf si l'utilisateur utilise une autre langue."
)
