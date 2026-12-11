# Assignment 7: Student Management API

A Python REST API using Flask and SQLite to manage student records.

## Features
- Create, view, update and delete student records (CRUD).
- SQLite database is created automatically.
- JSON request and response format.
- Validates required fields.
- Roll number and email must be unique.

## Requirements
- Python 3.9+
- pip

## Run the project

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

### Windows
```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5001/ in your browser.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | Get all students |
| GET | `/students/1` | Get student with ID 1 |
| POST | `/students` | Add a student |
| PUT | `/students/1` | Update student with ID 1 |
| DELETE | `/students/1` | Delete student with ID 1 |

## Example POST body
Send JSON to `http://127.0.0.1:5001/students`:
```json
{
  "name": "Riya Kulkarni",
  "roll_number": "STU004",
  "email": "riya@example.com",
  "course": "BCA"
}
```

## Example PUT body
Send JSON to `http://127.0.0.1:5001/students/1`:
```json
{
  "name": "Aarav Sharma",
  "roll_number": "STU001",
  "email": "aarav@example.com",
  "course": "BCA Second Year"
}
```

Use Postman, Thunder Client, or curl to test POST, PUT and DELETE.

## Example curl
```bash
curl http://127.0.0.1:5001/students

curl -X POST http://127.0.0.1:5001/students \
  -H "Content-Type: application/json" \
  -d '{"name":"Riya Kulkarni","roll_number":"STU004","email":"riya@example.com","course":"BCA"}'

curl -X PUT http://127.0.0.1:5001/students/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"Aarav Sharma","roll_number":"STU001","email":"aarav@example.com","course":"BCA Second Year"}'

curl -X DELETE http://127.0.0.1:5001/students/1
```

## Project structure
```text
assignment7_student_management_api/
├── app.py
├── database.py
├── requirements.txt
└── README.md
```

The `students.db` file is generated automatically on first run.
