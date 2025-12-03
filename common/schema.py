from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str
    name: str
    is_admin: bool =  False


class UserLogin(BaseModel):
    email: str
    password: str

class QuestionCreate(BaseModel):
    question: str
    option1: str
    option2: str
    option3: str
    option4: str
    correct_answer: str


class QuestionUpdate(BaseModel):
    id:int
    question: str
    option1: str
    option2: str
    option3: str
    option4: str
    correct_answer: str

class QuizSubmission(BaseModel):
    answers: dict