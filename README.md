# Student Management API

A REST API built with FastAPI and SQLite for managing student records.

## Endpoints
- POST /students — create a student
- GET /students — list all students
- GET /students/{id} — get one student
- PUT /students/{id} — update a student
- DELETE /students/{id} — delete a student

## Run locally
pip install -r requirements.txt
uvicorn main:app --reload