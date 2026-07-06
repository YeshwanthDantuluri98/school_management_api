from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import Base,engine
from app.models.student import Student
from app.models.teacher import Teacher
from app.models.user import User
from app.routes import student_routes, teacher_routes, auth_routes
from app.ai import direct_ai_routes, mcp_agent_routes


@asynccontextmanager
async def lifespan(app:FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    yield

app = FastAPI(
    title = "School Management API",
    description = "simple school management API for managing students, teachers, and classes",
    version = "1.0.0",
    lifespan= lifespan
)

app.include_router(auth_routes.router)
app.include_router(student_routes.router)
app.include_router(teacher_routes.router)
app.include_router(direct_ai_routes.router)
app.include_router(mcp_agent_routes.router)


@app.get("/")
async def root():
    return {"message": "Welcome to the School Management API!"}



