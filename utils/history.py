"""Gestion de l'historique d'une conversation."""
from datetime import datetime


class ConversationHistory:
    def __init__(self, system_prompt: str):
        self.system_prompt = system_prompt
        self.messages: list[dict] = []

    def add(self, role: str, content: str) -> None:
        self.messages.append({"role": role, "content": content})

    def pop_last(self) -> None:
        if self.messages:
            self.messages.pop()

    def reset(self, system_prompt: str | None = None) -> None:
        """Démarre une nouvelle conversation."""
        if system_prompt is not None:
            self.system_prompt = system_prompt
        self.messages.clear()

    def for_api(self) -> list[dict]:
        """Messages à envoyer au modèle (prompt système en premier)."""
        return [{"role": "system", "content": self.system_prompt}] + self.messages

    def to_text(self) -> str:
        """Export TXT de la conversation."""
        lines = [f"Conversation exportée le {datetime.now():%d/%m/%Y %H:%M}", ""]
        lines.append(f"[Prompt système] {self.system_prompt}\n")
        for m in self.messages:
            who = "Utilisateur" if m["role"] == "user" else "Assistant"
            lines.append(f"{who} : {m['content']}\n")
        return "\n".join(lines)

    def __len__(self) -> int:
        return len(self.messages)
