from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.student import Student
from app.models.teacher import Teacher


async def get_school_summary(db: AsyncSession):
    student_count_result = await db.execute(
        select(func.count(Student.id))
    )
    teacher_count_result = await db.execute(
        select(func.count(Teacher.id))
    )

    student_count = student_count_result.scalar()
    teacher_count = teacher_count_result.scalar()

    return {
        "total_students": student_count,
        "total_teachers": teacher_count
    }


async def get_students_by_class_section(
    db: AsyncSession,
    class_name: str,
    section: str
):
    result = await db.execute(
        select(Student).where(
            Student.class_name == class_name,
            Student.section == section
        ).order_by(Student.roll_number)
    )

    students = result.scalars().all()

    return [
        {
            "id": str(student.id),
            "name": student.name,
            "phone_number": student.phone_number,
            "class_name": student.class_name,
            "section": student.section,
            "gender": student.gender,
            "address": student.address,
            "date_of_birth": str(student.date_of_birth),
            "roll_number": student.roll_number,
            "email": student.email,
            "age": student.age
        }
        for student in students
    ]


async def get_all_students(db: AsyncSession):
    result = await db.execute(
        select(Student).order_by(
            Student.class_name,
            Student.section,
            Student.roll_number
        )
    )

    students = result.scalars().all()

    return [
        {
            "id": str(student.id),
            "name": student.name,
            "phone_number": student.phone_number,
            "class_name": student.class_name,
            "section": student.section,
            "gender": student.gender,
            "roll_number": student.roll_number,
            "email": student.email,
            "age": student.age
        }
        for student in students
    ]


async def get_all_teachers(db: AsyncSession):
    result = await db.execute(
        select(Teacher).order_by(Teacher.name)
    )

    teachers = result.scalars().all()

    return [
        {
            "id": str(teacher.id),
            "name": teacher.name,
            "phone_number": teacher.phone_number,
            "subject": teacher.subject,
            "gender": teacher.gender,
            "email": teacher.email,
            "teacher_school_id": teacher.teacher_school_id,
            "experience": teacher.experience,
            "salary": teacher.salary,
            "qualification": teacher.qualification,
            "age": teacher.age,
            "designation": teacher.designation
        }
        for teacher in teachers
    ]


async def get_teachers_by_subject(
    db: AsyncSession,
    subject: str
):
    result = await db.execute(
        select(Teacher).where(
            Teacher.subject.ilike(f"%{subject}%")
        ).order_by(Teacher.name)
    )

    teachers = result.scalars().all()

    return [
        {
            "id": str(teacher.id),
            "name": teacher.name,
            "phone_number": teacher.phone_number,
            "subject": teacher.subject,
            "email": teacher.email,
            "teacher_school_id": teacher.teacher_school_id,
            "experience": teacher.experience,
            "salary": teacher.salary,
            "qualification": teacher.qualification,
            "age": teacher.age,
            "designation": teacher.designation
        }
        for teacher in teachers
    ]