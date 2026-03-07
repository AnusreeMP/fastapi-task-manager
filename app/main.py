from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .database import Base, engine
from .routes import users, tasks
from fastapi.responses import FileResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router)
app.include_router(tasks.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# serve static files
app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.get("/", include_in_schema=False)
def login_page():
    return FileResponse("frontend/login.html")


@app.get("/register", include_in_schema=False)
def register_page():
    return FileResponse("frontend/register.html")


@app.get("/app", include_in_schema=False)
def dashboard():
    return FileResponse("frontend/index.html")