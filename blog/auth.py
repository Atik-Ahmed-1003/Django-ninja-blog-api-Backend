from django.contrib.auth.models import User
from django.core import signing
from ninja.security import HttpBearer



class AuthBearer(HttpBearer):
    def authenticate(self, request, token):
        try:
            data = signing.loads(token, salt="blog-token", max_age=60 * 60 * 24)  
            return User.objects.get(id=data["user_id"])
        except (signing.BadSignature, User.DoesNotExist):
            return None

