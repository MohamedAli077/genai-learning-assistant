# GenAI Learning Assistant

A Generative AI chatbot built using Python, LangChain, and Mistral AI.

## Features

* Conversation Memory
* LeetCode Mentor Mode
* Mock Interview Mode
* Progress Tracking
* Memory Reset
* Chat History

## Tech Stack

* Python
* LangChain
* Mistral AI
* python-dotenv

## Installation

```bash
git clone <repository-url>
cd genai-learning-assistant

pip install -r requirements.txt
```

Create a `.env` file:

```env
MISTRAL_API_KEY=your_api_key_here
```

Run:

```bash
python chat.py
```

## Commands

* `/history` - View conversation history
* `/clear` - Reset memory
* `/add <problem>` - Add completed problem
* `/progress` - View completed problems
* `/exit` - Exit chatbot

## Learning Outcomes

This project helped me learn:

* API Integration
* LangChain Message Architecture
* Prompt Engineering
* Conversation Memory
* File Handling
* Generative AI Fundamentals
