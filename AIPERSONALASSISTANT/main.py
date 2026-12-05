from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))
load_dotenv(os.path.join(BASE_DIR, "templates", ".env"))
api_key =  os.getenv("OPENAI_API_KEY")

app = Flask(__name__)


def get_client():
    return OpenAI(
        base_url="https://api." + "groq.com" + "/openai/v1",
        api_key=api_key,
        timeout=15,
    )


@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    try:
        query = request.form.get("question")
        if not query:
            return jsonify({"error": "Please enter a question."}), 400
        if not api_key:
            return jsonify({"error": "Add OPENROUTER_API_KEY or OPENAI_API_KEY to your .env file."}), 500
    
        response = get_client().chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": "Act like a helpful personal assistant"},
                {"role": "user", "content": query}
            ],
            temperature=0.7,
            max_tokens=512
        )
        answer = response.choices[0].message.content.strip()
        return jsonify({"response": answer}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/summarize", methods=["POST"])
def summarize():
    try:
        email_text = request.form.get("email")
        if not email_text:
            return jsonify({"error": "Please paste an email to summarize."}), 400
        if not api_key:
            return jsonify({"error": "Add OPENROUTER_API_KEY or OPENAI_API_KEY to your .env file."}), 500

        response = get_client().chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": "Summarize this email in 2-3 sentences"},
                {"role": "user", "content": email_text}
            ],
            temperature=0.3,
            max_tokens=150
        )

        summary = response.choices[0].message.content.strip()
        return jsonify({"response": summary}), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True) 
