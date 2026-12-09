from fastapi import FastAPI
from database import engine, Base
# create model means table
from model.student import Student
from model.course import Course
from routers.student_controller import router

Base.metadata.create_all(engine)
app = FastAPI(title="Student Management System")
app.include_router(router)