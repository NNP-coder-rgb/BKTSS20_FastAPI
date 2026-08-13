from fastapi import APIRouter, Depends
from database import get_db
from sqlalchemy.orm import Session
from schemas.student import StudentCreate
from schemas.student import StudentResponse
from typing import List
from services.student import get_all_ser, create_student_ser

router_student = APIRouter(prefix="/student")

@router_student.get("/", response_model=List[StudentResponse])
def get_all(db: Session = Depends(get_db)):
    result = get_all_ser(db=db)
    return result

@router_student.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    result = create_student_ser(db=db, student=student)
    return result