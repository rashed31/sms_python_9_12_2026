from database import Base
from sqlalchemy import Column, Integer, String, Float
class Course(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer)
    eng_marks = Column(Float)
    mant_marks = Column(Float)
    physic_marks = Column(Float)
