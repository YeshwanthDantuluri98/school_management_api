import uuid
from sqlalchemy import Column, String, Integer, Float
from sqlalchemy.dialects.postgresql import UUID

from app.database import Base


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True
    )

    name = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    subject = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    address = Column(String, nullable=True)

    teacher_school_id = Column(String, unique=True, index=True, nullable=False)

    experience = Column(Integer, nullable=True)
    salary = Column(Float, nullable=False)
    qualification = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    designation = Column(String, nullable=False)