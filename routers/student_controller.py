from fastapi import APIRouter, status
from schema import StudentCreate, StudentResponse, StudentUpdate
from service.student_service import StudentService

router = APIRouter(prefix="/student", tags=["Student Management System"])

@router.post("/student", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.add_student(student)

@router.get("/all")
def get_all_student():
    service = StudentService()
    return service.get_all_student()

@router.get("/search/{roll}")
def get_student_by_roll(roll: str):
    service = StudentService()
    return service.get_student_by_roll(roll)

@router.patch("/update/{roll}", status_code=status.HTTP_200_OK)
def update_student(roll: str, student: StudentUpdate):
    service = StudentService()
    return service.update_student(roll, student)

@router.delete("/delete/{roll}")
def delete_student(roll: str):
    service = StudentService()
    student = service.delete_student_by_roll(roll)
    if not student:
        return "Student with roll does not exist"
    return {
        "message": "Student deleted successfully",
        "student": student.std_roll
    }
