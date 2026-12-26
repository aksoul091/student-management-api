from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT ,
            course TEXT,
            marks INTEGER
                )
                """)

    conn.commit()
    conn.close()

init_db()
    

students_db = []

class Student(BaseModel):
    name: str
    course: str
    marks: int


@app.get("/")
def home():
    return {"message": "Hello Boss"}

@app.get("/students/{student_id}")
def get_student(student_id: int):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM students WHERE id = ?", (student_id,)
    ).fetchone()

    conn.close()

    if row is None:
        raise HTTPException(status_code = 404, detail = "Student not found")
    return dict(row)



@app.get("/search")
def search(course: str = "JEE", limit: int = 10):
    return {"course": course, "limit": limit}


@app.post("/students")
def create_student(student: Student):
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO students (name, course, marks) VALUES (?, ? , ?)",
        (student.name , student.course , student.marks)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {"message": "Student created", "id": new_id, "student": student}

@app.get("/students")
def list_students(course: str |None = None):
    conn = get_connection()
    if course:
        rows = conn.execute("SELECT * FROM students WHERE course = ?", (course,)).fetchall()
    else:
        rows = conn.execute("SELECT * FROM students").fetchall()

    conn.close()
    return [dict(row) for row in rows]


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE students SET name = ?, course = ? , marks = ? WHERE id = ? ",
        (student.name, student.course, student.marks, student_id)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail= "Student not found!")

    return {"message": "Student updated", "student_id": student_id}


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    conn = get_connection()
    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?", (student_id, )
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code = 404, detail= "Student not found!")

    return {"message": "Student deleted", "id": student_id}

