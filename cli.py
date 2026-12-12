"""Version terminal de l'assistant (Parties 2 et 3).

Commandes : /reset, /history, /model <nom>, /models, /system <texte>, /quit
"""
import config
import llm
from utils.history import ConversationHistory


def main() -> None:
    model = config.DEFAULT_MODEL
    history = ConversationHistory(config.DEFAULT_SYSTEM_PROMPT)
    print(f"Assistant (modèle : {model}). Tapez /quit pour quitter.")
    while True:
        try:
            text = input("\nVous > ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not text:
            continue
        if text == "/quit":
            break
        if text == "/reset":
            history.reset()
            print("Conversation réinitialisée.")
        elif text == "/history":
            for m in history.messages:
                print(f"[{m['role']}] {m['content']}")
        elif text == "/models":
            try:
                print("\n".join(llm.list_models()) or "Aucun modèle installé.")
            except llm.OllamaError as e:
                print(f"Erreur : {e}")
        elif text.startswith("/model "):
            model = text.split(maxsplit=1)[1]
            print(f"Modèle : {model}")
        elif text.startswith("/system "):
            history.reset(text.split(maxsplit=1)[1])
            print("Prompt système modifié, conversation réinitialisée.")
        else:
            history.add("user", text)
            try:
                print("Assistant > ", end="", flush=True)
                answer = ""
                for part in llm.chat_stream(model, history.for_api()):
                    print(part, end="", flush=True)
                    answer += part
                print()
                history.add("assistant", answer)
            except llm.OllamaError as e:
                history.pop_last()
                print(f"\nErreur : {e}")


if __name__ == "__main__":
    main()
