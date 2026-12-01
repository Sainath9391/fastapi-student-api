# Student Management API

A beginner-friendly REST API built with **Python** and **FastAPI**. This
project demonstrates the fundamentals of API development through student
record management, including CRUD operations, request validation, query
parameters, and automatic API documentation.

## Features

-   Create a student record
-   Retrieve all students
-   Filter students by course
-   Retrieve one student by ID
-   Update an existing student
-   Delete a student
-   Validate request data with Pydantic
-   Return meaningful HTTP error responses
-   Explore and test endpoints using Swagger UI

> **Note:** This starter project stores data in a Python dictionary (in
> memory). Student records are reset when the application restarts. Use
> a database for persistent storage in a production application.

## Tech Stack

-   Python
-   FastAPI
-   Pydantic
-   Uvicorn

## Project Structure

``` text
Fast_Api/
├── fastapi/              # Local virtual environment (do not commit)
├── main.py               # FastAPI application and endpoints
├── requirements.txt      # Python dependencies
├── .gitignore            # Files Git should ignore
└── README.md
```

The `fastapi/` directory is your local virtual environment. It should
not be uploaded to GitHub.

## 1. Prerequisites

Install:

-   Python 3.10 or newer
-   Git
-   A GitHub account

Check that Python and Git are available:

``` powershell
python --version
git --version
```

## 2. Create the Project and Virtual Environment

Open PowerShell and move into your project directory:

``` powershell
cd C:\Users\saina\Downloads\Fast_Api
```

Create a virtual environment named `fastapi`:

``` powershell
python -m venv fastapi
```

### Activate the virtual environment

For **Windows PowerShell**:

``` powershell
.\fastapi\Scripts\Activate.ps1
```

If PowerShell blocks script execution, allow scripts for the current
PowerShell process only:

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment:

``` powershell
.\fastapi\Scripts\Activate.ps1
```

When it is active, your prompt should begin with `(fastapi)`.

Other activation commands:

``` bat
:: Windows Command Prompt (CMD)
fastapi\Scripts\activate.bat
```

``` bash
# macOS / Linux
source fastapi/bin/activate
```

To leave the virtual environment:

``` powershell
deactivate
```

## 3. Install Dependencies

With the virtual environment activated, install FastAPI and its standard
dependencies:

``` powershell
pip install "fastapi[standard]"
```

Save the installed dependencies to `requirements.txt`:

``` powershell
pip freeze > requirements.txt
```

If you later add packages to the project, run
`pip freeze > requirements.txt` again.

## 4. Application Code (`main.py`)

Create a file named `main.py` in the project root and add:

``` python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Student Management API", version="1.0")


# Student data model and validation rules
class Student(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, examples=["Aarav Sharma"])
    age: int = Field(..., ge=5, le=100, examples=[20])
    course: str = Field(..., examples=["Computer Science"])
    grade: str | None = Field(default=None, examples=["A"])


# Temporary in-memory data store
students_db: dict[int, Student] = {
    1: Student(name="Aarav Sharma", age=20, course="Computer Science", grade="A"),
    2: Student(name="Priya Reddy", age=21, course="Data Science", grade="A+"),
}


# Root endpoint
@app.get("/")
def home():
    return {"message": "Welcome to the Student API! Go to /docs to test."}


# Create a student
@app.post("/students/{student_id}", status_code=201)
def create_student(student_id: int, student: Student):
    if student_id in students_db:
        raise HTTPException(status_code=400, detail="Student ID already exists")

    students_db[student_id] = student
    return {"message": "Student added successfully", "student": student}


# Get all students, with an optional course filter
@app.get("/students")
def get_all_students(course: str | None = None):
    if course:
        return {
            sid: student
            for sid, student in students_db.items()
            if student.course.lower() == course.lower()
        }

    return students_db


# Get one student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")

    return students_db[student_id]


# Update a student's complete record
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")

    students_db[student_id] = updated_student
    return {"message": "Student updated", "student": updated_student}


# Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")

    deleted = students_db.pop(student_id)
    return {"message": "Student deleted", "student": deleted}
```

### Data validation rules

  Field      Type               Validation
  ---------- ------------------ ------------------------------
  `name`     String             Required; 2--50 characters
  `age`      Integer            Required; between 5 and 100
  `course`   String             Required
  `grade`    String or `null`   Optional; defaults to `null`

## 5. Run the API Locally

Make sure the virtual environment is activated and the terminal is in
the project directory.

Start the development server:

``` powershell
uvicorn main:app --reload
```

Alternatively, if you installed `fastapi[standard]`, you can use:

``` powershell
fastapi dev main.py
```

The local API will be available at:

-   API root: `http://127.0.0.1:8000/`
-   Swagger UI: `http://127.0.0.1:8000/docs`
-   ReDoc: `http://127.0.0.1:8000/redoc`

To stop the server, press `Ctrl + C` in the terminal.

## 6. API Endpoints

  -----------------------------------------------------------------------------------------
  Method            Endpoint                            Purpose           Success status
  ----------------- ----------------------------------- ----------------- -----------------
  `GET`             `/`                                 Welcome message   200

  `POST`            `/students/{student_id}`            Create a student  201

  `GET`             `/students`                         Get all students  200

  `GET`             `/students?course=Data%20Science`   Filter students   200
                                                        by course         

  `GET`             `/students/{student_id}`            Get one student   200
                                                        by ID             

  `PUT`             `/students/{student_id}`            Replace a         200
                                                        student's         
                                                        complete record   

  `DELETE`          `/students/{student_id}`            Delete a student  200
  -----------------------------------------------------------------------------------------

### Example request body

Use this JSON body when testing the POST or PUT endpoint:

``` json
{
  "name": "Rahul Kumar",
  "age": 20,
  "course": "Computer Science",
  "grade": "A"
}
```

### Test the endpoints in Swagger UI

1.  Start the server using `uvicorn main:app --reload`.
2.  Open `http://127.0.0.1:8000/docs`.
3.  Expand an endpoint.
4.  Select **Try it out**.
5.  Enter the required path parameters and request body, if applicable.
6.  Select **Execute** and review the response.

Suggested test sequence:

1.  Use `GET /students` to view the two sample students.
2.  Use `GET /students/1` to retrieve the first student.
3.  Use `GET /students?course=Data%20Science` to filter by course.
4.  Use `POST /students/3` with the example JSON to create a student.
5.  Use `PUT /students/3` with a revised JSON body to replace that
    student's details.
6.  Use `DELETE /students/3` to delete the student.
7.  Try an unknown student ID to see the `404 Student not found`
    response.
8.  Try creating an already-used ID to see the
    `400 Student ID already exists` response.
9.  Try an invalid age or a name shorter than two characters to see
    automatic validation errors.

## 7. Common Responses and Troubleshooting

### `{"detail":"Not Found"}`

This usually means the requested URL does not match a registered route.
Check the path and HTTP method. For example, the student list is at
`/students`, while the interactive documentation is at `/docs`.

### `ModuleNotFoundError`

Check that the virtual environment is activated and install the project
dependencies:

``` powershell
pip install -r requirements.txt
```

### Port 8000 is already in use

Stop the other server process or run the application on another port:

``` powershell
uvicorn main:app --reload --port 8001
```

Then open `http://127.0.0.1:8001/docs`.

## 8. Prepare the Project for GitHub

Create a `.gitignore` file in the project root with:

``` gitignore
# Virtual environments
fastapi/
venv/
.venv/

# Python cache
__pycache__/
*.py[cod]

# Environment variables and local secrets
.env

# Editor / operating system files
.vscode/
.DS_Store
```

Make sure `requirements.txt` exists:

``` powershell
pip freeze > requirements.txt
```

Do not commit your virtual environment, secrets, or local environment
files.

## 9. Push the Project to GitHub

1.  Create a new repository on [GitHub](https://github.com/), for
    example `fastapi-student-api`.
2.  You can choose Public or Private.
3.  If you already have a local project, create the repository without
    initializing it with an additional README, `.gitignore`, or license.
4.  Open PowerShell in your project directory and run:

``` powershell
git init
git add .
git commit -m "Initial commit: Student Management API"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/fastapi-student-api.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

If Git says that the `origin` remote already exists, update it instead:

``` powershell
git remote set-url origin https://github.com/YOUR_USERNAME/fastapi-student-api.git
```

For future changes:

``` powershell
git add .
git commit -m "Describe your changes"
git push
```

## 10. Deploy on Render

This project can be deployed as a Render Web Service connected to your
GitHub repository.

1.  Sign in at [Render](https://render.com/).
2.  Choose **New** → **Web Service**.
3.  Connect your GitHub account if prompted.
4.  Select the `fastapi-student-api` repository.
5.  Configure the service:

  Setting         Value
  --------------- ------------------------------------------------
  Runtime         Python 3
  Build Command   `pip install -r requirements.txt`
  Start Command   `uvicorn main:app --host 0.0.0.0 --port $PORT`

6.  Choose an available instance plan.
7.  Create the Web Service and wait for the deployment to finish.
8.  When Render marks the service as live, open the service URL and add
    `/docs` to test the deployed API.

Your deployed URLs will look like:

``` text
https://YOUR-SERVICE-NAME.onrender.com/
https://YOUR-SERVICE-NAME.onrender.com/docs
```

Render assigns the actual service URL; replace the example with the URL
shown in your Render dashboard. Plan availability and limits can change,
so check Render's current pricing and service documentation before
choosing an instance.

### Important deployment note

The current application uses an in-memory Python dictionary. Data
created through the API is not stored permanently and can be lost when
the process restarts or the service is redeployed. For persistent
student records, connect the application to a database such as
PostgreSQL or SQLite and configure it appropriately for deployment.

## 11. Useful Links

-   [FastAPI Documentation](https://fastapi.tiangolo.com/)
-   [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
-   [Pydantic Documentation](https://docs.pydantic.dev/)
-   [Uvicorn Documentation](https://www.uvicorn.org/)
-   [GitHub](https://github.com/)
-   [Render Documentation](https://render.com/docs)

## Learning Outcomes

By completing this project, you practise:

-   Creating and activating a Python virtual environment
-   Installing and managing Python dependencies
-   Creating API routes with FastAPI
-   Using Pydantic models for request validation
-   Working with HTTP methods and status codes
-   Implementing basic CRUD operations
-   Testing APIs with Swagger UI
-   Tracking code with Git and GitHub
-   Deploying a Python API as a web service

------------------------------------------------------------------------

**Built for learning and practising FastAPI.**
