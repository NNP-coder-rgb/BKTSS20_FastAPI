from sqlalchemy import Column, Integer, String
from database import Base
from sqlalchemy.orm import relationship

class ClassroomModel(Base):
    __tablename__ = "classrooms"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    class_code = Column(String(20), nullable=False)
    class_name = Column(String(100), nullable=False)

    students = relationship("StudentModel", back_populates="classroom")