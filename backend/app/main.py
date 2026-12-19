
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.init_db import initialize_database
from app.routers.auth import router as auth_router

from app.routers.learning import router as learning_router
from app.routers.assessment import router as assessment_router
from app.routers.recommendations import router as recommendations_router
# from app.routers.temporary_seed import router as temporary_seed_router

app = FastAPI(
    title="CodeTutor API",
    description="Adaptive HTML & CSS Intelligent Tutoring System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:3000",
    "https://adaptive-html-css-tutoring-system.vercel.app",
],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.on_event("startup")
def startup():
    initialize_database()


app.include_router(auth_router)
app.include_router(learning_router)
app.include_router(assessment_router)
app.include_router(recommendations_router)
# app.include_router(temporary_seed_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to CodeTutor API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "CodeTutor"
    }
