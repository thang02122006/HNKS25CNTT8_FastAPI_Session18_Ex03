from fastapi import HTTPException
from sqlalchemy.orm import Session

from model.course import Course
from model.student import Student
from model.enrollment import Enrollment


def get_students_by_course(course_id: int, db: Session):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    students = (
        db.query(Student)
        .join(
            Enrollment,
            Enrollment.student_id == Student.id
        )
        .filter(
            Enrollment.course_id == course_id,
            Enrollment.status.in_(["STUDYING", "COMPLETED"]),
            Student.status == "ACTIVE"
        )
        .distinct()
        .order_by(Student.full_name.asc())
        .all()
    )

    return {
        "course_id": course.id,
        "course_name": course.name,
        "total_students": len(students),
        "students": students
    }