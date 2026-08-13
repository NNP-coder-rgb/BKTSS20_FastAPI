from sqlalchemy.orm import Session
from models.student import StudentModel
from schemas.student import StudentCreate
from fastapi import HTTPException, status

def get_all_ser(db: Session):
    return db.query(StudentModel).all()

def create_student_ser(db: Session, student: StudentCreate):
    check_class = db.query(StudentModel).filter(StudentModel.class_id == student.class_id).first()
    if not check_class:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lop hoc khong ton tai"
        )
    new_student = StudentModel(**student.model_dump(exclude_unset=True))
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student