# 🤖 mini-projet-llm-ollama

Assistant conversationnel intelligent basé sur un **LLM local** exécuté avec **Ollama**, avec une interface **Streamlit**.

## Fonctionnalités

- Envoi de questions au modèle et affichage des réponses (API HTTP d'Ollama)
- Conversation à plusieurs tours avec historique conservé
- Gestion des erreurs (Ollama éteint, timeout, modèle introuvable…)
- Réinitialisation / nouvelle conversation
- Choix du modèle parmi ceux installés
- Prompt système modifiable
- **Bonus** : streaming des réponses, réglage de la température, export TXT

## Structure

```
mini-projet-llm-ollama/
├── app.py            # interface Streamlit
├── cli.py            # version terminal
├── llm.py            # client HTTP Ollama
├── config.py         # configuration
├── requirements.txt
├── utils/history.py  # gestion de l'historique
└── screenshots/      # captures d'écran
```

## Installation

1. Installer [Ollama](https://ollama.com/download) puis télécharger un modèle :
   ```bash
   ollama pull llama3.2
   ollama run llama3.2      # test dans le terminal
   ```
2. Installer les dépendances Python :
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows  (Linux/Mac : source .venv/bin/activate)
   pip install -r requirements.txt
   ```

## Exécution

```bash
streamlit run app.py     # interface graphique
python cli.py            # version terminal (/reset /history /model /models /system /quit)
```

Le serveur Ollama doit tourner (`ollama serve`, lancé automatiquement par l'application de bureau).

## Le modèle utilisé : Llama 3.2 (3B)

| Caractéristique | Valeur |
|---|---|
| Éditeur | Meta |
| Paramètres | 3,2 milliards |
| Taille (quantification Q4_K_M) | 2,0 Go |
| Contexte | 131 072 tokens |
| Langues | Multilingue (dont le français) |
| Usage | Dialogue, résumé, questions-réponses |

Léger, il tourne sur un PC sans GPU dédié. Le modèle se change dans l'interface ; d'autres choix : `mistral`, `gemma2`, `phi3`.
Les caractéristiques exactes d'un modèle installé s'obtiennent avec `ollama show <modèle>`.

## Captures d'écran

**Interface Streamlit**

![Interface](screenshots/interface.png)

![Interface - conversation](screenshots/interface2.png)

**Test du modèle dans le terminal** (`ollama run llama3.2`)

![Terminal](screenshots/terminal.png)

**Caractéristiques du modèle** (`ollama show llama3.2`)

![Modèle](screenshots/modele.png)

## Configuration

Dans [config.py](config.py) : URL d'Ollama, modèle par défaut, prompt système, température.


