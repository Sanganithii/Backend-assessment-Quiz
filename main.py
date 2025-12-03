from fastapi import FastAPI

from common.database_conn import Base, engine
from routers.auth import auth
from routers.question import question
from routers.quiz import quiz



app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(question.router)
app.include_router(quiz.router)
