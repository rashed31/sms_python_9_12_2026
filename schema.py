from typing import Optional
from pydantic import BaseModel


class StudentCreate(BaseModel):
    name: str
    age: int
    std_roll: str
    dept: str
    session: str
    address: str

class StudentResponse(StudentCreate):
    id: int
    class Config:
        from_attributes = True

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    session: Optional[str] = None
    address: Optional[str] = None

