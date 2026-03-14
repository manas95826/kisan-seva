from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from main import ask_question

app = FastAPI()

class Question(BaseModel):
    text: str


@app.post("/ask")
def ask(q: Question):
    answer = ask_question(q.text)
    return {"answer": answer}


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Farmer Assistant</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body { font-family: Arial; padding: 20px; text-align: center; }
            input { width: 90%; padding: 10px; font-size: 16px; }
            button { padding: 10px 20px; font-size: 16px; margin-top: 10px; }
            #answer { margin-top: 20px; font-weight: bold; }
        </style>
    </head>
    <body>
        <h2>🌾 Farmer Assistant</h2>
        <input id="question" placeholder="Ask your question here">
        <br>
        <button onclick="ask()">Ask</button>
        <div id="answer"></div>

        <script>
        async function ask() {
            const q = document.getElementById("question").value;
            const response = await fetch("/ask", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({text: q})
            });
            const data = await response.json();
            document.getElementById("answer").innerText = data.answer;
        }
        </script>
    </body>
    </html>
    """