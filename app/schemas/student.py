from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID
from datetime import date


class StudentBase(BaseModel):
    name: str
    phone_number: str
    class_name: str
    section: str
    gender: str
    address: Optional[str] = None
    date_of_birth: date
    email: EmailStr
    age: int


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    phone_number: Optional[str] = None
    class_name: Optional[str] = None
    section: Optional[str] = None
    gender: Optional[str] = None
    address: Optional[str] = None
    date_of_birth: Optional[date] = None
    email: Optional[EmailStr] = None
    age: Optional[int] = None


class StudentResponse(StudentBase):
    id: UUID
    roll_number: int

    class Config:
        from_attributes = True