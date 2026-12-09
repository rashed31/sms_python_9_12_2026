from database import Base
from sqlalchemy import Column, Integer, String, Float
class Student(Base):
    __tablename__ = 'student'
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    age = Column(Integer)
    std_roll = Column(String(10))
    dept = Column(String(6))
    session = Column(String(10))
    address = Column(String(100))