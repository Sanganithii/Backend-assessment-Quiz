from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import random
from common.database_conn import get_db
from common.model import Question, QuizResult, User
from common.schema import QuizSubmission
from utils.security import  get_current_user

router = APIRouter(prefix="/quiz")


@router.get("/quiz")
def get_quiz(db: Session = Depends(get_db), user: User = Depends(get_current_user)):

    questions = db.query(Question).all()
    selected = random.sample(questions, 2)

    for q in selected:
        del q.correct_answer

    return selected

@router.post("/result")
def calculate_result(
    data: QuizSubmission,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    questions = db.query(Question).all()

    score = 0
    correct_answers = {}
    wrong_answers = {}

    total_answered = len(data.answers)

    for q in questions:

        if str(q.id) in data.answers:
            user_answer = data.answers[str(q.id)]
            actual_answer = q.correct_answer

            if user_answer == actual_answer:
                score += 1
                correct_answers[q.id] = actual_answer
            else:
                wrong_answers[q.id] = {
                    "your_answer": user_answer,
                    "correct_answer": actual_answer
                }

    result = QuizResult(user_id=user.id, score=score)
    db.add(result)
    db.commit()

    
    return {
        "name": user.name,
        "score": score,
        "total_answered": total_answered,
        "correct_answers": correct_answers,
        "wrong_answers": wrong_answers
    }
