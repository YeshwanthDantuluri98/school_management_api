from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.teacher import Teacher
from app.models.user import User
from app.core.dependencies import get_current_user, require_admin
from app.schemas.teacher import TeacherCreate, TeacherUpdate, TeacherResponse


router = APIRouter(
    prefix="/teachers",
    tags=["Teachers"]
)


@router.post("/", response_model=TeacherResponse, status_code=status.HTTP_201_CREATED)
async def create_teacher(
    teacher: TeacherCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    # Check duplicate email
    existing_email_query = await db.execute(
        select(Teacher).where(Teacher.email == teacher.email)
    )
    existing_email = existing_email_query.scalar_one_or_none()

    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Teacher with this email already exists"
        )

    # Check duplicate teacher school ID
    existing_school_id_query = await db.execute(
        select(Teacher).where(
            Teacher.teacher_school_id == teacher.teacher_school_id
        )
    )
    existing_school_id = existing_school_id_query.scalar_one_or_none()

    if existing_school_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Teacher school ID already exists"
        )

    new_teacher = Teacher(
        name=teacher.name,
        phone_number=teacher.phone_number,
        subject=teacher.subject,
        gender=teacher.gender,
        email=teacher.email,
        address=teacher.address,
        teacher_school_id=teacher.teacher_school_id,
        experience=teacher.experience,
        salary=teacher.salary,
        qualification=teacher.qualification,
        age=teacher.age,
        designation=teacher.designation
    )

    db.add(new_teacher)
    await db.commit()
    await db.refresh(new_teacher)

    return new_teacher


@router.get("/", response_model=List[TeacherResponse])
async def get_all_teachers(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Teacher).order_by(Teacher.name)
    )

    teachers = result.scalars().all()
    return teachers


@router.get("/{teacher_id}", response_model=TeacherResponse)
async def get_teacher_by_id(
    teacher_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Teacher).where(Teacher.id == teacher_id)
    )

    teacher = result.scalar_one_or_none()

    if not teacher:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )

    return teacher


@router.put("/{teacher_id}", response_model=TeacherResponse)
async def update_teacher(
    teacher_id: UUID,
    updated_teacher: TeacherUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    result = await db.execute(
        select(Teacher).where(Teacher.id == teacher_id)
    )

    teacher = result.scalar_one_or_none()

    if not teacher:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )

    update_data = updated_teacher.model_dump(exclude_unset=True)

    # If email is being updated, check duplicate email
    if "email" in update_data:
        existing_email_query = await db.execute(
            select(Teacher).where(
                Teacher.email == update_data["email"],
                Teacher.id != teacher_id
            )
        )
        existing_email = existing_email_query.scalar_one_or_none()

        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Teacher with this email already exists"
            )

    # If teacher_school_id is being updated, check duplicate school ID
    if "teacher_school_id" in update_data:
        existing_school_id_query = await db.execute(
            select(Teacher).where(
                Teacher.teacher_school_id == update_data["teacher_school_id"],
                Teacher.id != teacher_id
            )
        )
        existing_school_id = existing_school_id_query.scalar_one_or_none()

        if existing_school_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Teacher school ID already exists"
            )

    for key, value in update_data.items():
        setattr(teacher, key, value)

    await db.commit()
    await db.refresh(teacher)

    return teacher


@router.delete("/{teacher_id}", status_code=status.HTTP_200_OK)
async def delete_teacher(
    teacher_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    result = await db.execute(
        select(Teacher).where(Teacher.id == teacher_id)
    )

    teacher = result.scalar_one_or_none()

    if not teacher:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Teacher not found"
        )

    await db.delete(teacher)
    await db.commit()

    return {
        "message": "Teacher deleted successfully"
    }