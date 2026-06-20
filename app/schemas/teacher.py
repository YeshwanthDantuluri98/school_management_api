from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID


class TeacherBase(BaseModel):
    name: str
    phone_number: str
    subject: str
    gender: str
    email: EmailStr
    address: Optional[str] = None
    teacher_school_id: str
    experience: Optional[int] = None
    salary: float
    qualification: str
    age: int
    designation: str


class TeacherCreate(TeacherBase):
    pass


class TeacherUpdate(BaseModel):
    name: Optional[str] = None
    phone_number: Optional[str] = None
    subject: Optional[str] = None
    gender: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None
    teacher_school_id: Optional[str] = None
    experience: Optional[int] = None
    salary: Optional[float] = None
    qualification: Optional[str] = None
    age: Optional[int] = None
    designation: Optional[str] = None


class TeacherResponse(TeacherBase):
    id: UUID

    class Config:
        from_attributes = True