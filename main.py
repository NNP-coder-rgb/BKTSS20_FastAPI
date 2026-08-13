from fastapi import FastAPI
from database import Base, engine
from models.student import StudentModel
from models.classroom import ClassroomModel
from routers.student import router_student
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Khoi dong FastAPI!"
    }

app.include_router(router_student)