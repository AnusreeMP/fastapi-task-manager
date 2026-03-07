# 🚀 FastAPI Task Manager

A full-stack **Task Manager API and Web App** built with **FastAPI**, **JWT Authentication**, **SQLite**, and a simple **HTML/CSS/JavaScript frontend**.
The application allows users to manage personal tasks securely with authentication.

---

# 📌 Features

### 🔐 Authentication

* User registration
* User login with **JWT authentication**
* Secure access to user-specific tasks

### 📋 Task Management

Authenticated users can:

* Create a task
* View all their tasks
* View a specific task
* Mark a task as completed
* Delete a task

Users can **only access their own tasks**.

---

# ⚙️ Tech Stack

**Backend**

* FastAPI
* SQLAlchemy
* SQLite
* JWT Authentication
* Passlib (password hashing)

**Frontend**

* HTML
* CSS
* JavaScript (Fetch API)

**Testing**

* Pytest

**DevOps**

* Docker

---

# 📂 Project Structure

```
fastapi-task-manager
│
├── app
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   └── routes
│       ├── users.py
│       └── tasks.py
│
├── frontend
│   ├── index.html
│   ├── login.html
│   └── register.html
│
├── static
│   └── script.js
│
├── tests
│   └── test_tasks.py
│
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# 🔑 API Endpoints

## Authentication

| Method | Endpoint    | Description                 |
| ------ | ----------- | --------------------------- |
| POST   | `/register` | Register a new user         |
| POST   | `/login`    | Login and receive JWT token |

---

## Tasks

| Method | Endpoint               | Description            |
| ------ | ---------------------- | ---------------------- |
| POST   | `/tasks`               | Create a task          |
| GET    | `/tasks`               | Get all tasks          |
| GET    | `/tasks/{id}`          | Get specific task      |
| PUT    | `/tasks/{id}/complete` | Mark task as completed |
| DELETE | `/tasks/{id}`          | Delete task            |

---

# 📊 Extra Features

* Pagination (`/tasks?page=1`)
* Filtering (`/tasks?completed=true`)
* Secure user task ownership
* Responsive UI dashboard
* Basic test cases using **pytest**
* Docker container support

---

# ▶️ Run Locally

### 1️⃣ Clone the repository

```
git clone https://github.com/AnusreeMP/fastapi-task-manager.git
cd fastapi-task-manager
```

### 2️⃣ Create virtual environment

```
python -m venv venv
```

### 3️⃣ Activate environment

Windows

```
venv\Scripts\activate
```

Mac/Linux

```
source venv/bin/activate
```

### 4️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 5️⃣ Run server

```
uvicorn app.main:app --reload
```

Open:

```
http://localhost:8000/docs
```

---

# 🐳 Run with Docker

Build image

```
docker build -t fastapi-task-manager .
```

Run container

```
docker run -p 8000:8000 fastapi-task-manager
```

Open:

```
http://localhost:8000/docs
```

---

# 🧪 Run Tests

```
pytest
```

---

# 📷 Application Screenshots

Add screenshots of:

* Login Page
* Register Page
* Task Dashboard
* API Docs

---

# 👩‍💻 Author

**Anusree Prakash**

GitHub
https://github.com/AnusreeMP

---

# ⭐ If you like this project

Give it a **star ⭐ on GitHub**!
