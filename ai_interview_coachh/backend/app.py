# backend/app.py - full minimal server
import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv
import requests

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not set in environment variables")

app = Flask(__name__)

def call_gemini_api(prompt: str, temperature=0.7, max_tokens=500):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={API_KEY}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens}
    }
    headers = {"Content-Type": "application/json"}
    resp = requests.post(url, json=payload, headers=headers)
    if resp.status_code != 200:
        return {"error": resp.text}, resp.status_code
    data = resp.json()
    try:
        candidates = data.get("candidates", [])
        if candidates:
            cand = candidates[0]
            content = cand.get("content", {})
            parts = content.get("parts", [])
            if parts:
                text = "".join([p.get("text", "") for p in parts])
                return {"result": text}, 200
            if "output" in cand:
                return {"result": cand["output"]}, 200
        if "text" in data:
            return {"result": data["text"]}, 200
    except Exception as e:
        return {"error": "Parse error: " + str(e)}, 500
    return {"error": "No output"}, 500

@app.route("/generate_question", methods=["POST"])
def generate_question():
    body = request.json or {}
    role = body.get("role", "Data Scientist")
    difficulty = body.get("difficulty", "medium")
    prompt = f"Generate a {difficulty} level interview question for the role of {role}."
    res, status = call_gemini_api(prompt, temperature=0.7, max_tokens=500)
    return jsonify(res), status

@app.route("/evaluate_answer", methods=["POST"])
def evaluate_answer():
    body = request.json or {}
    question = body.get("question", "")
    answer = body.get("answer", "")
    role = body.get("role", "Data Scientist")
    prompt = (
        f"Evaluate the following answer for a {role} interview question.\n"
        f"Question: {question}\n"
        f"Answer: {answer}\n"
        "Provide constructive feedback and a score out of 10."
    )
    res, status = call_gemini_api(prompt, temperature=0.0, max_tokens=500)
    return jsonify(res), status

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
