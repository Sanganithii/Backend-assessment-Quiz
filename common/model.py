from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .database_conn import Base
from passlib.context import CryptContext


pwd = CryptContext(schemes=["argon2"], deprecated="auto")



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    password = Column(String)
    name = Column(String)
    is_admin = Column(Boolean, default=False)

    def verify_password(self, plain_password: str):
        return pwd.verify(plain_password, self.password)

    def set_password(self, plain_password: str):
        self.password = pwd.hash(plain_password)


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(String)
    option1 = Column(String)
    option2 = Column(String)
    option3 = Column(String)
    option4 = Column(String)
    correct_answer = Column(String)


class QuizResult(Base):
    __tablename__ = "quiz_results"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    score = Column(Integer)

    user = relationship("User")
