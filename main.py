from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator
from models import User
import re

app = FastAPI()


@app.get("/")
def get_html():
    return FileResponse("index.html")


class Numbers(BaseModel):
    num1: int
    num2: int


@app.post("/calculate")
def calculate(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}


user = User(name="ТВОЁ ИМЯ И ФАМИЛИЯ", id=1)


@app.get("/users")
def get_user():
    return user


class UserAge(BaseModel):
    name: str
    age: int


@app.post("/user")
def check_user(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }


class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_bad_words(cls, value):
        forbidden_words = ["кринж", "рофл", "вайб"]

        for word in forbidden_words:
            if re.search(word, value, re.IGNORECASE):
                raise ValueError("Использование недопустимых слов")

        return value


feedbacks = []


@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }