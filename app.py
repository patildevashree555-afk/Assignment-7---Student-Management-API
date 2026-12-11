from flask import Flask, request, jsonify
from database import init_db, get_connection

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify({
        "message": "Assignment 7 - Student Management API",
        "endpoints": {
            "GET /students": "Get all students",
            "GET /students/<id>": "Get a student by ID",
            "POST /students": "Create a student",
            "PUT /students/<id>": "Update a student",
            "DELETE /students/<id>": "Delete a student"
        }
    })

@app.get("/students")
def get_students():
    with get_connection() as conn:
        students = conn.execute(
            "SELECT id, name, roll_number, email, course FROM students ORDER BY id"
        ).fetchall()
    return jsonify([dict(student) for student in students]), 200

@app.get("/students/<int:student_id>")
def get_student(student_id):
    with get_connection() as conn:
        student = conn.execute(
            "SELECT id, name, roll_number, email, course FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(dict(student)), 200

@app.post("/students")
def create_student():
    data = request.get_json(silent=True) or {}
    required = ("name", "roll_number", "email", "course")
    missing = [key for key in required if not str(data.get(key, "")).strip()]
    if missing:
        return jsonify({"error": "Missing required fields", "fields": missing}), 400

    try:
        with get_connection() as conn:
            cursor = conn.execute(
                """INSERT INTO students (name, roll_number, email, course)
                   VALUES (?, ?, ?, ?)""",
                tuple(data[key].strip() for key in required)
            )
            new_id = cursor.lastrowid
        return jsonify({"message": "Student created successfully", "id": new_id}), 201
    except Exception:
        return jsonify({"error": "Could not create student. Roll number and email must be unique."}), 400

@app.put("/students/<int:student_id>")
def update_student(student_id):
    data = request.get_json(silent=True) or {}
    required = ("name", "roll_number", "email", "course")
    missing = [key for key in required if not str(data.get(key, "")).strip()]
    if missing:
        return jsonify({"error": "Missing required fields", "fields": missing}), 400

    with get_connection() as conn:
        cursor = conn.execute(
            """UPDATE students
               SET name = ?, roll_number = ?, email = ?, course = ?
               WHERE id = ?""",
            tuple(data[key].strip() for key in required) + (student_id,)
        )
        updated = cursor.rowcount
    if updated == 0:
        return jsonify({"error": "Student not found"}), 404
    return jsonify({"message": "Student updated successfully"}), 200

@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
        deleted = cursor.rowcount
    if deleted == 0:
        return jsonify({"error": "Student not found"}), 404
    return jsonify({"message": "Student deleted successfully"}), 200

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5001)
