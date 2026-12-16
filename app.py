from flask import Flask, jsonify, render_template, request

from rag import build_chatbot

app = Flask(__name__)

print("Loading student database and AI models...")
STUDENT_COUNT, answer_question = build_chatbot()
print(f"Ready: {STUDENT_COUNT} students loaded")


@app.get("/")
def index():
    return render_template("index.html", student_count=STUDENT_COUNT)


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    question = str(data.get("message", "")).strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400

    try:
        answer = answer_question(question)
        return jsonify({"answer": answer})
    except Exception as error:
        app.logger.exception("Chat request failed")
        return jsonify({"error": f"The assistant could not answer: {error}"}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
