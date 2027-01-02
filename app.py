
from flask import Flask, render_template, request
from skill_gap import analyze_skill_gap
import sqlite3
import json
from datetime import datetime

app = Flask(__name__)

DATABASE = "skill_gap.db"


def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS student_analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            career TEXT NOT NULL,
            student_skills TEXT,
            matched_skills TEXT,
            missing_skills TEXT,
            match_percentage REAL,
            learning_roadmap TEXT,
            analysis_date TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_analysis(student_name, career, student_skills, result):
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        INSERT INTO student_analysis (
            student_name, career, student_skills,
            matched_skills, missing_skills,
            match_percentage, learning_roadmap, analysis_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student_name,
        career,
        json.dumps(student_skills),
        json.dumps(result["Matched Skills"]),
        json.dumps(result["Missing Skills"]),
        result["Match Percentage"],
        json.dumps(result["Learning Roadmap"]),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    student_name = request.form["student_name"]
    career = request.form["career"]
    skills_text = request.form["skills"]

    student_skills = [
        skill.strip()
        for skill in skills_text.split(",")
        if skill.strip()
    ]

    result = analyze_skill_gap(career, student_skills)

    save_analysis(student_name, career, student_skills, result)

    return render_template(
        "result.html",
        student_name=student_name,
        result=result
    )


@app.route("/history")
def history():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    records = conn.execute("""
        SELECT * FROM student_analysis
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return render_template("history.html", records=records)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
