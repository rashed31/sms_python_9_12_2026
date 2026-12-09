"""
FastAPI backend for frontend-bootstrap-advanced, backed by MySQL.
Run schema.sql in MySQL Workbench first, then:
    pip install fastapi uvicorn mysql-connector-python email-validator
    python main.py
Serves on http://127.0.0.1:8000, matching script.js's API_URL.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
import mysql.connector

app = FastAPI()
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

DB_CONFIG = {
    "host": "localhost",
    "user": "fetchapp",
    "password": "fetchapp_pw",
    "database": "student_mgmt",
}


def get_db():
    return mysql.connector.connect(**DB_CONFIG)


def comment_for(avg):
    if avg >= 80:
        return "Excellent"
    if avg >= 70:
        return "Very Good"
    if avg >= 60:
        return "Good"
    return "Need Improvement"


def with_average(row):
    avg = round((row["english_score"] + row["math_score"] + row["history_score"]) / 3, 2)
    row["average"] = avg
    row["comment"] = comment_for(avg)
    return row


class StudentCreate(BaseModel):
    name: str
    age: int = Field(ge=18, le=30)
    email: EmailStr
    roll: int
    session: str
    english_score: int = Field(ge=0, le=100)
    math_score: int = Field(ge=0, le=100)
    history_score: int = Field(ge=0, le=100)


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    english_score: Optional[int] = Field(default=None, ge=0, le=100)
    math_score: Optional[int] = Field(default=None, ge=0, le=100)
    history_score: Optional[int] = Field(default=None, ge=0, le=100)


@app.get("/students")
def list_students():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM students ORDER BY roll")
    rows = [with_average(r) for r in cur.fetchall()]
    cur.close()
    db.close()
    return rows


@app.get("/students/{roll}")
def get_student(roll: int):
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM students WHERE roll=%s", (roll,))
    row = cur.fetchone()
    cur.close()
    db.close()
    if not row:
        raise HTTPException(status_code=404, detail=f"No student found with roll {roll}")
    return with_average(row)


@app.post("/students", status_code=201)
def create_student(s: StudentCreate):
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT roll FROM students WHERE roll=%s", (s.roll,))
    if cur.fetchone():
        cur.close()
        db.close()
        raise HTTPException(status_code=400, detail=f"Roll {s.roll} already exists")
    cur.execute(
        "INSERT INTO students (roll, name, age, email, session, english_score, math_score, history_score) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
        (s.roll, s.name, s.age, s.email, s.session, s.english_score, s.math_score, s.history_score),
    )
    db.commit()
    cur.close()
    db.close()
    return get_student(s.roll)


@app.patch("/students/{roll}")
def update_student(roll: int, s: StudentUpdate):
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM students WHERE roll=%s", (roll,))
    existing = cur.fetchone()
    cur.close()
    if not existing:
        db.close()
        raise HTTPException(status_code=404, detail=f"No student found with roll {roll}")

    name = s.name if s.name is not None else existing["name"]
    email = s.email if s.email is not None else existing["email"]
    english = s.english_score if s.english_score is not None else existing["english_score"]
    math = s.math_score if s.math_score is not None else existing["math_score"]
    history = s.history_score if s.history_score is not None else existing["history_score"]

    cur2 = db.cursor()
    cur2.execute(
        "UPDATE students SET name=%s, email=%s, english_score=%s, math_score=%s, history_score=%s WHERE roll=%s",
        (name, email, english, math, history, roll),
    )
    db.commit()
    cur2.close()
    db.close()
    return get_student(roll)


@app.delete("/students/{roll}")
def delete_student(roll: int):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM students WHERE roll=%s", (roll,))
    deleted = cur.rowcount
    db.commit()
    cur.close()
    db.close()
    if not deleted:
        raise HTTPException(status_code=404, detail=f"No student found with roll {roll}")
    return {"message": f"Student {roll} deleted"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
