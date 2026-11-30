from django.contrib.auth.models import User
from ninja import Router
from ninja.errors import HttpError
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.core import signing
from ninja import Router
from ninja.errors import HttpError
from .auth import AuthBearer

from .schemas import LoginIn, RegisterIn, TokenOut, UserOut

from .schemas import RegisterIn, UserOut

router = Router()


@router.post("/register", response={201: UserOut})
def register(request, data: RegisterIn):
    if User.objects.filter(username=data.username).exists():
        raise HttpError(400, "Username already taken")
    user = User.objects.create_user(
        username=data.username,
        password=data.password,
        email=data.email,
    )
    return 201, user

@router.post("/login", response=TokenOut)
def login(request, data: LoginIn):
    user = authenticate(username=data.username, password=data.password)
    if user is None:
        raise HttpError(401, "Invalid username or password")
    token = signing.dumps({"user_id": user.id}, salt="blog-token")
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me", response=UserOut, auth=AuthBearer())
def me(request):
    return request.auth