from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Student Management API", version="1.0")

# 1. Define the data structure & validation rules using Pydantic
class Student(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, examples=["Aarav Sharma"])
    age: int = Field(..., ge=5, le=100, examples=[20])
    course: str = Field(..., examples=["Computer Science"])
    grade: str | None = Field(default=None, examples=["A"])

# 2. Fake in-memory database (pre-populated with sample data)
students_db: dict[int, Student] = {
    1: Student(name="Aarav Sharma", age=20, course="Computer Science", grade="A"),
    2: Student(name="Priya Reddy", age=21, course="Data Science", grade="A+"),
}

@app.get("/")
def home():
    return {"message": "Welcome to the Student API! Go to /docs to test."}

# 3. CREATE: Add a new student
@app.post("/students/{student_id}", status_code=201)
def create_student(student_id: int, student: Student):
    if student_id in students_db:
        raise HTTPException(status_code=400, detail="Student ID already exists")
    students_db[student_id] = student
    return {"message": "Student added successfully", "student": student}

# 4. READ ALL: Get a list of all students (with optional course filter)
@app.get("/students")
def get_all_students(course: str | None = None):
    if course:
        return {
            sid: s for sid, s in students_db.items() 
            if s.course.lower() == course.lower()
        }
    return students_db

# 5. READ ONE: Get a single student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    return students_db[student_id]

# 6. UPDATE: Modify an existing student's details
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    students_db[student_id] = updated_student
    return {"message": "Student updated", "student": updated_student}

# 7. DELETE: Remove a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    deleted = students_db.pop(student_id)
    return {"message": "Student deleted", "student": deleted}
