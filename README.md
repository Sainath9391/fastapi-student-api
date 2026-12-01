<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:009688,50:0284C7,100:4F46E5&height=210&section=header&text=Student%20Management%20API&fontSize=52&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=High-Performance%20REST%20API%20%7C%20FastAPI%20%7C%20Pydantic%20v2%20%7C%20Swagger%20UI&descAlignY=56&descSize=15&descColor=e2e8f0" />

</div>

<div align="center">

<img src="https://readme-typing-svg.herokuapp.com?font=JetBrains+Mono&weight=600&size=18&duration=3500&pause=1000&color=009688&center=true&vCenter=true&width=750&height=50&lines=RESTful+CRUD+Operations+%7C+FastAPI+%26+Python+3.11%2B;Automatic+Schema+Validation+%7C+Pydantic+v2;Interactive+Swagger+UI+%26+ReDoc+Documentation;Cloud-Ready+Deployment+%7C+Uvicorn+%26+Render" alt="Typing SVG" />

<br/>

[![Python](https://img.shields.io/badge/Python%203.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic%20v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-499848?style=for-the-badge&logo=gunicorn&logoColor=white)](https://www.uvicorn.org/)
[![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://render.com/)

<br/>

[![License](https://img.shields.io/badge/License-MIT-4F46E5?style=flat-square)](#)
[![Status](https://img.shields.io/badge/Status-Active%20%26%20Ready-22C55E?style=flat-square)](#)
[![Docs](https://img.shields.io/badge/OpenAPI-Swagger%20UI%20%7C%20ReDoc-009688?style=flat-square)](#)
[![Validation](https://img.shields.io/badge/Validation-Strict%20Type%20Hints-0284C7?style=flat-square)](#)

<br/>

[**📚 Swagger Docs**](#-api-reference) &nbsp;·&nbsp; [**🚀 Getting Started**](#-getting-started) &nbsp;·&nbsp; [**☁️ Deployment**](#-deployment)

</div>

<br/>

---

<div align="center">
<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png" width="100%"/>
</div>

## &nbsp; Table of Contents

&nbsp;&nbsp;[01 &nbsp; Overview](#-overview) &nbsp;·&nbsp;
[02 &nbsp; Why It Was Built](#-why-it-was-built) &nbsp;·&nbsp;
[03 &nbsp; Core Features](#-core-features) &nbsp;·&nbsp;
[04 &nbsp; System Architecture](#-system-architecture)

&nbsp;&nbsp;[05 &nbsp; How It Works](#-how-it-works) &nbsp;·&nbsp;
[06 &nbsp; Tech Stack](#-tech-stack) &nbsp;·&nbsp;
[07 &nbsp; Project Structure](#-project-structure) &nbsp;·&nbsp;
[08 &nbsp; Getting Started](#-getting-started)

&nbsp;&nbsp;[09 &nbsp; Validation Rules](#-validation-rules) &nbsp;·&nbsp;
[10 &nbsp; API Reference](#-api-reference) &nbsp;·&nbsp;
[11 &nbsp; Deployment](#-deployment) &nbsp;·&nbsp;
[12 &nbsp; Example Interaction](#-example-interaction)

&nbsp;&nbsp;[13 &nbsp; Limitations](#-limitations) &nbsp;·&nbsp;
[14 &nbsp; Future Improvements](#-future-improvements) &nbsp;·&nbsp;
[15 &nbsp; Author](#-author)

<div align="center">
<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/colored.png" width="100%"/>
</div>

<br/>

## ◈ Overview

**Student Management API** is a lightweight, high-performance RESTful backend built with **FastAPI** and **Pydantic v2**. It supports full CRUD operations (Create, Read, Update, Delete), query-parameter filtering by course, strict request payload validation, and auto-generated interactive documentation via Swagger UI and ReDoc.

> _A clean, type-safe Python API that validates data automatically and documents itself out of the box._

<br/>

## ◈ Why It Was Built

Building backend APIs from scratch often involves repetitive boilerplate code for parsing JSON, checking data types, handling HTTP status codes, and writing manual API documentation.

```
  Manual input checks        →  Replaced by automatic Pydantic type & constraint validation
  Missing API documentation  →  Auto-generated interactive Swagger UI (/docs) & ReDoc (/redoc)
  Silent runtime crashes     →  Structured HTTPException responses (400, 404, 422)
  Slow setup overhead        →  Single-file architecture ready for local or cloud deployment
```

This project serves as a clean, production-patterned FastAPI foundation for managing student records and testing REST workflows.

<br/>

## ◈ Core Features

**⚡ Full CRUD Operations**  
Create (`POST`), retrieve (`GET`), update (`PUT`), and delete (`DELETE`) student records using standard REST conventions.

**🛡️ Automatic Pydantic Validation**  
Enforces field constraints (string length, numeric age ranges, required vs. optional fields) before route handlers execute.

**🔍 Course Query Filtering**  
Filter students dynamically via query strings such as `GET /students?course=Data%20Science`.

**📖 Interactive API Documentation**  
Live testing interface available immediately at `/docs` (Swagger UI) and `/redoc` (ReDoc) with pre-filled schema examples.

**🚨 Standardized Error Handling**  
Returns clear JSON error payloads with proper HTTP status codes (`201 Created`, `400 Bad Request`, `404 Not Found`, `422 Unprocessable Entity`).

<br/>

## ◈ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Client / Swagger UI (/docs)                  │
│   Sends HTTP requests (GET · POST · PUT · DELETE) + JSON body   │
└──────────────────────────────┬──────────────────────────────────┘
                               │  HTTP / ASGI
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Uvicorn ASGI Web Server                      │
│               Routes incoming requests to app                   │
└──────────────────────────────┬──────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                FastAPI Application — main.py                    │
│                                                                 │
│  ┌──────────────────────┐     ┌──────────────────────────────┐  │
│  │  Pydantic Validator  │     │  Route Handlers              │  │
│  │  Student(BaseModel)  │──►  │  CRUD logic + HTTPException  │  │
│  │  Types & Field rules │     │  JSON serialization          │  │
│  └──────────────────────┘     └──────────────┬───────────────┘  │
└──────────────────────────────────────────────┼──────────────────┘
                                               │
                                               ▼
┌─────────────────────────────────────────────────────────────────┐
│               In-Memory Store — students_db                     │
│        dict[int, Student] pre-seeded with sample records        │
└─────────────────────────────────────────────────────────────────┘
```

<br/>

## ◈ How It Works

**Step 1 — Server Starts via Uvicorn**

Running `uvicorn main:app --reload` loads the `app = FastAPI()` instance from `main.py` and initializes `students_db` with sample records.

**Step 2 — Client Sends a Request**

A user, frontend app, or Swagger UI sends a request (e.g., `POST /students/3`) with a JSON payload.

**Step 3 — Pydantic Validates Payload**

FastAPI checks path parameter types (`student_id: int`) and validates the JSON body against the `Student` schema. Invalid inputs immediately return `422 Unprocessable Entity`.

**Step 4 — Route Executes Business Logic**

The endpoint checks for duplicate or missing IDs, raises `HTTPException` (`400` or `404`) when needed, or updates `students_db`.

**Step 5 — JSON Response Returned**

FastAPI serializes the Python dictionary or Pydantic model into a clean JSON response with the appropriate HTTP status code.

<br/>

## ◈ Tech Stack

<div align="center">

| Layer | Technology | Role |
|:---:|:---:|:---|
| **Language** | Python 3.11+ | Core runtime with modern union type hints (`str \| None`) |
| **Framework** | FastAPI | Routing, dependency injection, OpenAPI schema generation |
| **Validation** | Pydantic v2 | Data parsing, type coercion, `Field(...)` constraints |
| **Server** | Uvicorn | High-speed ASGI server for local development & production |
| **Storage** | Python `dict` | Lightweight in-memory key-value store for fast prototyping |
| **Deployment** | Render | Cloud web service hosting directly from GitHub |

</div>

<br/>

## ◈ Project Structure

```
fastapi-student-api/
│
├── main.py               # FastAPI app, Pydantic Student model, and CRUD routes
├── requirements.txt      # Pinned Python dependencies for deployment
├── .gitignore            # Excludes virtual environments, __pycache__, and .env
└── README.md             # Project documentation
```

<br/>

## ◈ Getting Started

**Prerequisites**

- Python 3.11 or higher
- `pip` package manager

**Install & Run Locally**

```bash
# 1. Clone the repository
git clone [https://github.com/Sainath9391/fastapi-student-api.git](https://github.com/Sainath9391/fastapi-student-api.git)
cd fastapi-student-api

# 2. Create and activate a virtual environment
# Windows (PowerShell):
python -m venv fastapi
.\fastapi\Scripts\Activate.ps1

# macOS / Linux:
python3 -m venv fastapi
source fastapi/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the development server
uvicorn main:app --reload
```

**Access the API**

- **Root Welcome:** `http://127.0.0.1:8000/`
- **Interactive Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc Documentation:** `http://127.0.0.1:8000/redoc`

<br/>

## ◈ Validation Rules

Every incoming `POST` and `PUT` request body is validated against the `Student` Pydantic schema:

<div align="center">

| Field | Type | Required | Constraints | Example |
|:---:|:---:|:---:|:---|:---|
| `name` | `string` | ✅ Yes | Minimum 2 chars, maximum 50 chars | `"Aarav Sharma"` |
| `age` | `integer` | ✅ Yes | Between `5` and `100` inclusive (`ge=5, le=100`) | `20` |
| `course` | `string` | ✅ Yes | Non-empty string | `"Computer Science"` |
| `grade` | `string \| null` | ❌ Optional | Defaults to `null` if omitted | `"A"` |

</div>

<br/>

## ◈ API Reference

<div align="center">

| Method | Endpoint | Description | Success Code | Error Codes |
|:---:|:---|:---|:---:|:---:|
| `GET` | `/` | Health & welcome message | `200 OK` | — |
| `GET` | `/students` | List all students (supports `?course=` filter) | `200 OK` | — |
| `GET` | `/students/{student_id}` | Fetch a single student by ID | `200 OK` | `404` |
| `POST` | `/students/{student_id}` | Create a new student record | `201 Created` | `400`, `422` |
| `PUT` | `/students/{student_id}` | Update an existing student's details | `200 OK` | `404`, `422` |
| `DELETE` | `/students/{student_id}` | Delete a student record by ID | `200 OK` | `404` |

</div>

### Sample Request Payload (`POST` / `PUT`)

```json
{
  "name": "Rohan Verma",
  "age": 22,
  "course": "Artificial Intelligence",
  "grade": "A"
}
```

<br/>

## ◈ Example Interaction

```http
POST /students/3 HTTP/1.1
Content-Type: application/json

{
  "name": "Rohan Verma",
  "age": 22,
  "course": "Artificial Intelligence",
  "grade": "A"
}
```

**Response (`201 Created`):**

```json
{
  "message": "Student added successfully",
  "student": {
    "name": "Rohan Verma",
    "age": 22,
    "course": "Artificial Intelligence",
    "grade": "A"
  }
}
```

<br/>

## ◈ Deployment

This API can be deployed as a Web Service on **[Render](https://render.com)**:

<div align="center">

| Setting | Value |
|:---:|:---|
| **Runtime** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| **Docs Path** | `/docs` |

</div>

<br/>

## ◈ Limitations

- **In-Memory Storage:** Data lives in a Python dictionary (`students_db`) and resets whenever the server restarts or spins down on free hosting tiers.
- **Manual ID Assignment:** Clients supply `student_id` in the `POST` path rather than receiving an auto-incremented database ID.
- **Full Replacement on Update:** `PUT` requires sending the entire `Student` object rather than partial field updates (`PATCH`).
- **Open Access:** Endpoints do not currently require authentication or role-based permissions.

<br/>

## ◈ Future Improvements

- [ ] 🗄️ **Database Persistence** — Integrate SQLite or PostgreSQL using SQLModel / SQLAlchemy
- [ ] 🔢 **Auto-Generated IDs** — Generate primary keys automatically on `POST /students`
- [ ] ✏️ **Partial Updates** — Add a `PATCH /students/{student_id}` endpoint for single-field edits
- [ ] 🔐 **JWT Authentication** — Protect `POST`, `PUT`, and `DELETE` routes with OAuth2 / JWT tokens
- [ ] 📄 **Pagination & Sorting** — Add `limit`, `offset`, and sorting query parameters to `GET /students`
- [ ] 🧪 **Automated Tests** — Add `pytest` unit and integration tests using FastAPI's `TestClient`

<br/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:4F46E5,50:0284C7,100:009688&height=120&section=footer" />

<div align="center">

## ◈ Author

**Sainath Pendalwar**  
_B.Tech CSE (Data Science) &nbsp;·&nbsp; Full Stack Developer &nbsp;·&nbsp; AI Enthusiast_

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Sainath9391)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/pendalwar-sainath-598169349)
[![Portfolio](https://img.shields.io/badge/Portfolio-7C3AED?style=for-the-badge&logo=vercel&logoColor=white)](https://sainath9391.github.io/SmartPortfolio_Sainath/)
[![Gmail](https://img.shields.io/badge/Gmail-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:sainathpendalwar43@gmail.com)

<br/>

⭐ **Star this repo** if it helped you learn FastAPI &nbsp;·&nbsp; 🔁 **Fork** to build your own API &nbsp;·&nbsp; 💡 **Open an issue** with suggestions

</div>
