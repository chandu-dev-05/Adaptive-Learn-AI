
import os
import secrets

from flask import Flask, jsonify, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

import db
import engine

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY") or secrets.token_hex(32)

db.init()


def student():
    rows = db.run(
        "SELECT * FROM students WHERE email=?",
        (session.get("email", ""),)
    )
    return rows[0] if rows else None


def get_scores(email):
    rows = db.run(
        "SELECT concept, score FROM results WHERE email=?",
        (email,)
    )
    return {row["concept"]: row["score"] for row in rows}


def state(s):
    scores = get_scores(s["email"])

    return jsonify(
        name=s["name"],
        goal=s["goal"],
        subjects=engine.subjects(),
        path=engine.learning_path(s["goal"], scores)
    )


def error(msg, code=400):
    return jsonify(error=msg), code


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/subjects")
def get_subjects():
    return jsonify(subjects=engine.subjects())


@app.post("/api/login")
def login():
    d = request.get_json() or {}

    email = d.get("email", "").strip().lower()
    password = d.get("password", "")
    goal = d.get("goal", "").strip()

    if "@" not in email or len(password) < 6:
        return error("Enter a valid email and a password of 6+ characters.")

    if goal not in engine.subjects():
        return error("Please select a valid learning subject.")

    session["email"] = email
    s = student()

    if s is None:
        name = d.get("name", "").strip()[:100]

        if not name:
            session.clear()
            return error("Please enter your name.")

        db.run(
            "INSERT INTO students VALUES (?,?,?,?)",
            (
                email,
                name,
                generate_password_hash(password),
                goal
            )
        )

    elif not check_password_hash(s["password"], password):
        session.clear()
        return error("Wrong password.", 401)

    else:
        db.run(
            "UPDATE students SET goal=? WHERE email=?",
            (goal, email)
        )

    return state(student())


@app.post("/api/subject")
def change_subject():
    s = student()

    if not s:
        return error("Please log in first.", 401)

    d = request.get_json() or {}
    goal = d.get("goal", "").strip()

    if goal not in engine.subjects():
        return error("Please select a valid subject.")

    db.run(
        "UPDATE students SET goal=? WHERE email=?",
        (goal, s["email"])
    )

    return state(student())


@app.get("/api/graph")
def graph():
    s = student()

    if not s:
        return error("Please log in first.", 401)

    scores = get_scores(s["email"])
    path = engine.learning_path(s["goal"], scores)

    nodes = [
        {
            "id": item["id"],
            "name": item["name"],
            "status": item["status"],
            "score": item["score"]
        }
        for item in path
    ]

    node_ids = {item["id"] for item in path}

    edges = [
        {"from": prerequisite, "to": concept}
        for concept in node_ids
        for prerequisite in engine.GRAPH[concept]
        if prerequisite in node_ids
    ]

    return jsonify(nodes=nodes, edges=edges)


@app.get("/api/quiz/<cid>")
def quiz(cid):
    s = student()

    if not s or cid not in engine.BY_ID:
        return error("Not available.", 404)

    allowed = {
    item["id"]
    for item in engine.learning_path(
        s["goal"],
        get_scores(s["email"])
    )
    if item["status"] != "locked"
}

    if cid not in allowed:
        return error("This concept is not in your selected subject.", 403)

    questions = engine.BY_ID[cid]["quiz"]

    return jsonify([
        {
            "q": question["q"],
            "options": question["options"]
        }
        for question in questions
    ])


@app.post("/api/quiz/<cid>")
def submit(cid):
    s = student()

    if not s or cid not in engine.BY_ID:
        return error("Not available.", 404)

    allowed = {
        item["id"]
        for item in engine.learning_path(
            s["goal"],
            get_scores(s["email"])
        )
        if item["status"] != "locked"
    }

    if cid not in allowed:
        return error("This concept is not in your selected subject.", 403)

    questions = engine.BY_ID[cid]["quiz"]
    data = request.get_json() or {}
    answers = data.get("answers", [])

    if not isinstance(answers, list) or len(answers) != len(questions):
        return error("Answer every question.")

    if any(
        not isinstance(answer, int)
        or isinstance(answer, bool)
        or answer < 0
        or answer >= len(question["options"])
        for answer, question in zip(answers, questions)
    ):
        return error("Invalid quiz answers.")

    score = round(
        100 * sum(
            answer == question["answer"]
            for answer, question in zip(answers, questions)
        ) / len(questions)
    )

    db.run(
        "INSERT INTO results (email, concept, score) VALUES (?,?,?) ON CONFLICT (email, concept) DO UPDATE SET score = EXCLUDED.score",
        (s["email"], cid, score)
    )
    db.run(
    "INSERT INTO quiz_attempts (email, concept, score) VALUES (?,?,?)",
    (s["email"], cid, score)
)
    return state(student())


@app.get("/api/quiz-history")
def quiz_history():
    s = student()

    if not s:
        return error("Please log in.", 401)

    rows = db.run(
        """
        SELECT concept, score, created_at
        FROM quiz_attempts
        WHERE email = ?
        ORDER BY created_at DESC
        """,
        (s["email"],)
    )

    history = []

    for row in rows:
        concept = engine.BY_ID.get(row["concept"])

        history.append({
            "concept": concept["name"] if concept else row["concept"],
            "score": row["score"],
            "date": str(row["created_at"])
        })

    scores = [row["score"] for row in rows]

    analytics = {
        "total_attempts": len(scores),
        "average_score": round(sum(scores) / len(scores), 1) if scores else 0,
        "highest_score": max(scores) if scores else 0
    }

    return jsonify({
        "history": history,
        "analytics": analytics
    })

if __name__ == "__main__":
    app.run(debug=True)

