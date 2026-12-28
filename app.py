from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

from database import (
    initialize_database,
    save_decision,
    get_decisions,
    save_message
)

from brain import ask_nexora, analyze_decision
from decision_scanner import scan_decision


load_dotenv()

app = Flask(__name__)

initialize_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}

    message = str(data.get("message", "")).strip()

    if not message:
        return jsonify({
            "error": "Please enter a message."
        }), 400

    if len(message) > 5000:
        return jsonify({
            "error": "Message is too long."
        }), 400

    try:
        answer = ask_nexora(message)

        save_message("user", message)
        save_message("assistant", answer)

        return jsonify({
            "response": answer
        })

    except Exception:
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": "AI request failed. Check your API configuration and server logs."
        }), 500


@app.route("/api/decision", methods=["POST"])
def decision():
    data = request.get_json(silent=True) or {}

    goal = str(data.get("goal", "")).strip()
    choice = str(data.get("decision", "")).strip()
    reasoning = str(data.get("reasoning", "")).strip()

    if not all([goal, choice, reasoning]):
        return jsonify({
            "error": "All three fields are required."
        }), 400

    if any(len(value) > 5000 for value in [goal, choice, reasoning]):
        return jsonify({
            "error": "Each field must contain at most 5000 characters."
        }), 400

    try:
        analysis = analyze_decision(goal, choice, reasoning)

        decision_id = save_decision(
            goal,
            choice,
            reasoning
        )

        return jsonify({
            "id": decision_id,
            "analysis": analysis
        })

    except Exception:
        app.logger.exception("Decision analysis failed")
        return jsonify({
            "error": "Analysis failed. Check your API configuration and server logs."
        }), 500


@app.route("/api/decisions", methods=["GET"])
def decisions():
    return jsonify(get_decisions())


# ======================================
# DECISION DNA MEMORY SCANNER
# ======================================

@app.route("/api/scan", methods=["POST"])
def scan():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request."
        }), 400

    goal = data.get("goal", "")
    decision = data.get("decision", "")
    reasoning = data.get("reasoning", "")

    if not all(
        isinstance(value, str)
        for value in [goal, decision, reasoning]
    ):
        return jsonify({
            "error": "All fields must contain text."
        }), 400

    goal = goal.strip()
    decision = decision.strip()
    reasoning = reasoning.strip()

    if not all([goal, decision, reasoning]):
        return jsonify({
            "error": "Complete all three fields."
        }), 400

    if any(
        len(value) > 5000
        for value in [goal, decision, reasoning]
    ):
        return jsonify({
            "error": "Each field must be under 5001 characters."
        }), 400

    try:
        result = scan_decision(
            goal,
            decision,
            reasoning
        )

        return jsonify({
            "analysis": result
        })

    except Exception:
        app.logger.exception("Memory scan failed")

        return jsonify({
            "error": "Memory scan failed. Check the terminal."
        }), 500


# ======================================
# START NEXORA AI
# ======================================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )