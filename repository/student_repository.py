from database import session
from model.student import Student

class StudentRepository:
    def __init__(self):
        self.connection = session()

    # add student into database
    def add_student(self, student: Student):
        self.connection.add(student)
        self.connection.flush()
        model = self.connection.refresh(student)
        self.connection.commit()
        return model

    # see all student
    def get_all_students(self):
        return self.connection.query(Student).all()


    # single student search by std_roll
    def get_student(self, roll:str):
        return self.connection.query(Student).filter(Student.std_roll == roll ).first()


    # update student information
    def update_student(self, roll:str, data: dict):
        student = self.connection.query(Student).filter(Student.std_roll == roll).first()
        if student is None:
            return
        for key, value in data.items():
            setattr(student, key, value)
        self.connection.commit()
        self.connection.refresh(student)
        return student

    # delete student by std_roll
    def delete_student(self, roll: str):
        student = self.connection.query(Student).filter(Student.std_roll == roll).first()

        if student:
            self.connection.delete(student)
            self.connection.commit()
        return student