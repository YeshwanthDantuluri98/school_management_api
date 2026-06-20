import uuid
from sqlalchemy import Column, String, Integer, Date
from sqlalchemy.dialects.postgresql import UUID

from app.database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True
    )

    name = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)

    class_name = Column("class", String, nullable=False)

    section = Column(String, nullable=False)
    gender = Column(String, nullable=False)
    address = Column(String, nullable=True)
    date_of_birth = Column(Date, nullable=False)

    roll_number = Column(Integer, nullable=False)

    email = Column(String, unique=True, index=True, nullable=False)
    age = Column(Integer, nullable=False)

