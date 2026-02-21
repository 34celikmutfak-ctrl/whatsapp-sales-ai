from flask import Flask, request
import openai
import os

app = Flask(__name__)

openai.api_key = os.environ.get("OPENAI_API_KEY")

@app.route("/", methods=["GET"])
def home():
    return "WhatsApp Sales AI is running."

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    user_message = data.get("message", "")

    if not user_message:
        return "No message", 400

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a professional industrial kitchen sales assistant."},
            {"role": "user", "content": user_message}
        ]
    )

    reply = response.choices[0].message.content

    return {"reply": reply}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
