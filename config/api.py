from ninja import NinjaAPI

from blog.api import router as blog_router
from blog.auth_api import router as auth_router

api = NinjaAPI(title="Blog API")


@api.get("/hello")
def hello(request):
    return {"message": "Hello from Django Ninja!"}


api.add_router("/blog/", blog_router)
api.add_router("/auth/", auth_router)
