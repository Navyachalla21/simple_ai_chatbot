# Simple AI Chatbot (Ollama + Streamlit)

A lightweight, fully local AI chatbot built with Ollama and Streamlit. It runs a large language model on your own machine, so it needs no cloud API, no API keys, and no internet connection during inference.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-UI-red) ![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black)

📄 [View the full project report with screenshots (PDF)](Simple_AI_Chatbot.pdf)

<!-- Add a screenshot of the chat screen here, for example:
![Chat screen](screenshots/chat.png) -->

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Sample Prompts Tested](#sample-prompts-tested)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [What I Learned](#what-i-learned)
- [Author](#author)

## Overview

This project shows how to build an end-to-end AI application around a locally hosted language model. A Streamlit web interface captures the user's question, sends it to a local Ollama model, and streams the answer into a chat window while keeping the full conversation history.

The app lists the models installed in Ollama and defaults to **Llama 3** when it is available. For machines with limited RAM (4 GB or less), a compact model such as **TinyLlama** (~1.1B parameters) works well.

## Features

- Modern chat interface with styled message bubbles, avatars and starter prompt cards
- Runs 100% locally, so your prompts never leave your machine
- **Live streaming replies** that appear word by word
- **Model selector** that lists installed Ollama models (for example `llama3`, `tinyllama`, `gemma:2b`, `mistral`)
- **Online/offline indicator** that shows whether Ollama is running
- **Selectable personalities**: helpful assistant, friendly tutor, concise expert and interview coach
- **Creativity slider** to control the model's temperature
- **Clear chat** and **Download chat** (as a text file) buttons
- Friendly error messages when Ollama is not running or a model is not installed
- Persistent conversation history within a session (Streamlit session state)

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Frontend / UI | Streamlit (with custom CSS and theme) |
| LLM Runtime | Ollama |
| Models | Llama 3 (default), TinyLlama, Gemma, Mistral and others |
| Connection | Ollama REST API through the `requests` library |

## How It Works

1. The user types a question into Streamlit's `chat_input` box, or clicks a starter prompt.
2. The app sends the conversation, the chosen personality and the temperature to the local Ollama server (`http://localhost:11434`).
3. Ollama runs the model on the local machine and streams the response back.
4. The reply is displayed as it is generated, and the conversation is stored in `st.session_state` so the history stays on screen.

## Project Structure

```
simple_ai_chatbot/
├── .streamlit/
│   └── config.toml         # Theme colours
├── app.py                  # Streamlit application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── Simple_AI_Chatbot.pdf   # Full project report with screenshots
└── .gitignore
```

## Getting Started

### Prerequisites

- Python 3.10 or higher (3.12 recommended; very new versions may not have prebuilt packages yet)
- [Ollama](https://ollama.com/download) installed and running
- At least 4 GB of RAM for a small model such as TinyLlama, and about 8 GB for Llama 3

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Navyachalla21/YOUR-REPO-NAME.git
   cd YOUR-REPO-NAME
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   On macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download a model**
   ```bash
   ollama pull llama3
   ```
   For a smaller model on low-RAM machines, use `ollama pull tinyllama` instead.

## Usage

Make sure Ollama is running (its icon appears in the system tray), then start the application:

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

- Type a question in the input box at the bottom and press Enter, or click a starter prompt.
- Use the sidebar to pick an installed model, choose a personality and adjust creativity.
- Click **Clear chat** to start a new conversation, or **Download chat** to save it.

To use another model, pull it first and it will appear in the sidebar list:

```bash
ollama pull gemma:2b
```

## Sample Prompts Tested

- What is Streamlit?
- Explain Ollama in one line.
- Give me 3 study tips.
- What is Python used for?
- Suggest a healthy breakfast.

Screenshots of these interactions are available in [Simple_AI_Chatbot.pdf](Simple_AI_Chatbot.pdf).

## Limitations

- Very small models such as TinyLlama can give inaccurate, repetitive or incomplete answers. Larger models such as Llama 3 or Mistral give better quality but need more RAM.
- Response speed depends on your hardware (CPU/GPU and available memory).
- Conversation history is stored only for the current session and is lost when the page is refreshed.

## Future Improvements

- Save and load chat history to disk
- Add file upload and document Q&A
- Add a maximum response length control
- Show response time and token count

## What I Learned

- Running a large language model locally with Ollama, without a cloud API
- Building an interactive web UI in Python with Streamlit, including chat components, streaming and session state
- Customising Streamlit's look with themes and CSS
- How hardware constraints such as available RAM affect which models can run, and the trade-off between model size and response quality
- Connecting a Python backend (Ollama) to a frontend (Streamlit) to create a complete working AI application

## Author

**Navyashree K N**
GitHub: [@Navyachalla21](https://github.com/Navyachalla21)
