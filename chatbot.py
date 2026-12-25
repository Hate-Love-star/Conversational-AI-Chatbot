from openai import OpenAI
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from html import escape
import markdown
import bleach
import os

client = OpenAI(
    api_key= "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",
    base_url="https://api.groq.com/openai/v1"
)

app = FastAPI()

chat_log = [
    {"role": "system", "content": "You are a helpful assistant. Give clear, concise, and well-formatted responses."}
]

@app.get("/", response_class=HTMLResponse)
def home():
    return display_chat()

@app.post("/", response_class=HTMLResponse)
def chat(user_input: str = Form(...)):

    chat_log.append(
        {"role": "user", "content": user_input}
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=chat_log,
        temperature=0.6
    )

    bot_response = response.choices[0].message.content

    chat_log.append(
        {"role": "assistant", "content": bot_response}
    )

    return display_chat()


def display_chat():
    page = open("index.html").read()
    history = ""

    for message in chat_log[1:]:

        if message["role"] == "user":
            history += '<div class="user">'
            history += "<b>You:</b> "
            history += escape(message["content"])
            history += "</div>"

        else:
            history += '<div class="assistant">'
            history += "<b>Chatbot:</b>"
            history += bleach.clean(
                markdown.markdown(message["content"]),
                tags=["p", "b", "strong", "em", "ul", "ol",
                      "li", "br", "pre", "code", "h1", "h2",
                      "h3", "blockquote"],
                strip=True
            )
            history += "</div>"

    return page.replace("<!-- CHAT -->", history)