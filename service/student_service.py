from repository.student_repository import StudentRepository
from schema import StudentCreate, StudentResponse, StudentUpdate
from model.student import Student


class StudentService:
    def __init__(self):
        self.repository = StudentRepository()

    def add_student(self, student_create: StudentCreate):
        model = Student(**student_create.model_dump())
        db_object = self.repository.add_student(model)
        # return StudentResponse.model_validate(db_object)


    def get_all_student(self):
        students = self.repository.get_all_students()
        response_list = []
        for student in students:
            response_list.append(StudentResponse.model_validate(student))
        return response_list

    def get_student_by_roll(self, roll: str):
        student = self.repository.get_student(roll)
        return student

    def update_student(self, roll: str, student_update: StudentUpdate):
        data = student_update.model_dump(exclude_unset=True, exclude_none=True)
        db_object = self.repository.update_student(roll, data)
        return StudentResponse.model_validate(db_object)

    def delete_student_by_roll(self, roll):
        student = self.repository.delete_student(roll)
        return student
