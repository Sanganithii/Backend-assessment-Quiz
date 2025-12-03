from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from common.crud import Crud
from common.schema import QuestionCreate,QuestionUpdate
from common.model import Question, User
from common.database_conn import get_db
from utils.security import get_current_user

crud = Crud()
router = APIRouter(prefix="/questions")


def admin_only(user: User):
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admins only to allow crud question")

@router.post("/create/question")
def add_question(request: QuestionCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    admin_only(user)
    created = crud.create_record(db, Question, request)
    return {
        "message": "Question created successfully",
        "data": created
    }


@router.get("/read/questions/{id}")
def get_question(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    admin_only(user)
    record = crud.read_record(db, Question, id)
    if not record:
        raise HTTPException(status_code=404, detail="Question not found")
    return {
        "message": "Question fetched successfully",
        "data": record
    }


@router.get("/list/questions")
def list_questions(db: Session = Depends(get_db), user=Depends(get_current_user)):
    admin_only(user)
    list = crud.list_record(db, Question)
    if not list:
        raise HTTPException(status_code=404, detail="Questions not found")
    return {
        "message": "Question listed successfully",
        "data": list
    }



@router.put("/update/questions")
def update_question(request: QuestionUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    admin_only(user)
    updated = crud.edit_record(db, Question, request.id, request)
    if not updated:
        raise HTTPException(status_code= 404, detail="Id not found")
    return {
        "message": "Question updated successfully",
        "data": updated
    }



@router.delete("/delete/questions/{id}")
def delete_question(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    admin_only(user)
    deleted = crud.delete_record(db, Question, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Question not found")
    return {"message": "Deleted successfully"}

