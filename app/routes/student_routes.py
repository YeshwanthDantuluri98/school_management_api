from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.student import Student
from app.models.user import User
from app.core.dependencies import get_current_user, require_admin
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse

router = APIRouter(
    prefix = "/students",
    tags = ["Students"]
)

# Creating student
@router.post("/",response_model= StudentResponse, status_code= status.HTTP_201_CREATED)
async def create_student(student: StudentCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(require_admin)):
    existing_student_query = await db.execute(select(Student).where(Student.email == student.email))
    existing_student = existing_student_query.scalar_one_or_none()

    if existing_student:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT)
    
    max_roll_query = await db.execute(
        select(func.max(Student.roll_number)).where(
            Student.class_name == student.class_name,
            Student.section == student.section
        )
    )

    max_roll_number = max_roll_query.scalar()
    next_roll_number = 1 if max_roll_number is None else max_roll_number + 1
    '''
    if there are already 3 students in class 123
    '''

    new_student = Student(
        name = student.name,
        phone_number = student.phone_number,
        class_name = student.class_name,
        section = student.section,
        gender = student.gender,
        address = student.address,
        date_of_birth = student.date_of_birth,
        roll_number = next_roll_number,
        email = student.email,
        age = student.age
    )

    db.add(new_student)
    await db.commit()
    await db.refresh(new_student)
    
    return new_student

# getting students
@router.get("/",response_model=List[StudentResponse], status_code= status.HTTP_200_OK)
async def get_all_students(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = await db.execute(
        select(Student).order_by(
            Student.class_name,
            Student.section,
            Student.roll_number
        )
    )
    students = result.scalars().all()
    return students

#getting student based on id
@router.get("/{student_id}", response_model = StudentResponse, status_code=status.HTTP_200_OK)
async def get_student_by_id(student_id : UUID, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = await db.execute(select(Student).where(Student.id == student_id))

    student = result.scalar_one_or_none()

    if not student:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "Student not found"
        )

    return student

#updating the student
@router.put("/{student_id}",response_model = StudentResponse, status_code=status.HTTP_201_CREATED)
async def update_student(student_id: UUID, updated_student: StudentUpdate, db: AsyncSession = Depends(get_db), current_user: User = Depends(require_admin)):
    result = await db.execute(select(Student).where(Student.id == student_id))

    student = result.scalar_one_or_none()

    if not student:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "Student not found"
        )
    
    old_class_name = student.class_name
    old_section = student.section

    update_data = updated_student.model_dump(exclude_unset= True)
    #converting the pydantic schema to pythonic version 

    for key,value in update_data.items():
        setattr(student,key,value)
    
    class_or_section_changed = (
        student.class_name != old_class_name or student.section != old_section
    )

    if class_or_section_changed:
        max_roll_query = await db.execute(
            select(func.max(student.roll_number)).where(
                Student.class_name == student.class_name,
                Student.section == student.section,
                Student.id != student.id
            )
        )

        max_roll_number = max_roll_query.scalar()
        student.roll_number = 1 if max_roll_number is None else max_roll_number + 1
    
    await db.commit()
    await db.refresh(student)

    return student

#delete the student
@router.delete("/{student_id}", status_code=status.HTTP_200_OK)
async def delete_student(student_id: UUID, db: AsyncSession = Depends(get_db), current_user: User = Depends(require_admin)):
    result = await db.execute(
        select(Student).where(Student.id == student_id)
                              )
    student = result.scalar_one_or_none()

    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "Student not found"
        )
    await db.delete(student)
    await db.commit()
    return {
        "message": "Student deleted Successfully"
    }
    
