from datetime import datetime

from ninja import Field, Schema


class PostOut(Schema):
    id: int
    title: str
    content: str
    author: str = Field(..., alias="author.username")
    created_at: datetime

class RegisterIn(Schema):
    username: str = Field(..., min_length=3, max_length=30)
    password: str = Field(..., min_length=6)
    email: str = ""


class UserOut(Schema):
    id: int
    username: str
    email: str
    is_staff: bool

class LoginIn(Schema):
    username: str
    password: str


class TokenOut(Schema):
    access_token: str
    token_type: str = "bearer"

class PostIn(Schema):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)