# Conversational AI Chatbot

A beginner-friendly Python chatbot originally developed in 2025 and reconstructed and updated in December 2026. It uses FastAPI, HTML, CSS and the Groq API through the OpenAI Python library.

## Features
- Interactive web interface
- Conversation context and history during a server session
- Markdown-formatted AI responses with HTML sanitization

## Run locally

```bash
python3 -m pip install -r requirements.txt
export GROQ_API_KEY="your-private-key"
python3 -m uvicorn chatbot:app --reload
```

Create a key at https://console.groq.com/keys and open http://127.0.0.1:8000 in your browser. Never commit your API key.

## Screenshot

Earlier working version, before the latest styling updates:

![Earlier chatbot interface](screenshot.webp)

## Limitations

Designed for local, single-user use. History is held in memory and cleared on restart. It is shared between visitors, so do not deploy publicly without session isolation and API usage controls. API availability and limits depend on Groq.
