# GenAI Learning Assistant

A command-line chatbot for practicing DSA and technical interviews, built with Python, LangChain, and Mistral AI.

## Modes

- **LeetCode Mentor:** uses a system prompt that asks the model to guide the student with questions and one hint at a time, rather than immediately giving a full solution.
- **Interview Mode:** uses a system prompt that asks the model to conduct a technical interview, ask one question at a time, and give feedback.

These behaviors are prompt instructions, not guarantees about every model response. The app does not connect to LeetCode or execute submitted code.

## How it works

The script loads environment variables with `python-dotenv` and initializes `mistral-small-latest` through LangChain. After a mode is selected, user messages and model replies are kept in an in-memory message list and sent with each model call.

Chat history lasts only for the current session. Problem names entered with `/add` are appended to a local `progress.txt` file; progress is recorded manually, not checked against solved submissions.

## Run locally

```bash
git clone https://github.com/MohamedAli077/genai-learning-assistant.git
cd "genai-learning-assistant/AI CHATBOT"
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a local `.env` file inside `AI CHATBOT`:

```dotenv
MISTRAL_API_KEY=your_api_key_here
```

Use your own Mistral API key and keep it private. Do not commit `.env` to Git. Model calls require internet access and a Mistral account with API access; provider charges may apply.

Start the chatbot from `AI CHATBOT`, then choose `1` or `2`:

```bash
python chat.py
```

## Commands

| Command | What it does |
| --- | --- |
| `/history` | Prints user and assistant messages from the current session. |
| `/clear` | Clears the current chat while keeping the selected mode. |
| `/add <problem>` | Appends a problem name to `progress.txt`. |
| `/progress` | Prints the contents of `progress.txt`. |
| `/exit` | Ends the chat. |

The script uses the current working directory for `progress.txt`, so run it from `AI CHATBOT` to use the included progress file. The current version is a terminal app with no saved chat history, automated answer checking, or handling for API errors.

## Tech stack

Python, LangChain, langchain-core, langchain-mistralai, and python-dotenv.

See the [original project README](AI%20CHATBOT/README.md) for the earlier project notes. The commands above account for the repository's nested folder structure.
