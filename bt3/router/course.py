from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from schema.course import CourseStudentsResponse
from service.course import get_students_by_course


router = APIRouter(
    prefix="/courses",
    tags=["courses"]
)


@router.get(
    "/{course_id}/students",
    response_model=CourseStudentsResponse
)
def get_course_students(
    course_id: int,
    db: Session = Depends(get_db)
):
    return get_students_by_course(course_id, db)