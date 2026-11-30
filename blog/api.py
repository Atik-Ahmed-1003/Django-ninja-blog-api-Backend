from typing import List

from ninja import Router
from django.shortcuts import get_object_or_404
from ninja.errors import HttpError

from .models import Post
from .schemas import PostOut, PostIn
from .auth import AuthBearer


router = Router()

def can_modify(user, post):
    return user.is_staff or post.author_id == user.id


@router.get("/posts", response=List[PostOut])
def list_posts(request):
    return Post.objects.select_related("author")

@router.get("/posts/{post_id}",response=PostOut)
def get_post(request,post_id:int):
    return get_object_or_404(Post.objects.select_related("author"), id=post_id)

@router.post("/posts", response={201: PostOut}, auth=AuthBearer())
def create_post(request, data: PostIn):
    post = Post.objects.create(
        author=request.auth,
        title=data.title,
        content=data.content,
    )
    return 201, post

@router.put("/posts/{post_id}", response=PostOut, auth=AuthBearer())
def update_post(request, post_id: int, data: PostIn):
    post = get_object_or_404(Post.objects.select_related("author"), id=post_id)
    if not can_modify(request.auth, post):
        raise HttpError(403, "You can only edit your own posts")
    post.title = data.title
    post.content = data.content
    post.save()
    return post

@router.delete("/posts/{post_id}", response={204: None}, auth=AuthBearer())
def delete_post(request, post_id: int):
    post = get_object_or_404(Post, id=post_id)
    if not can_modify(request.auth, post):
        raise HttpError(403, "You can only delete your own posts")
    post.delete()
    return 204, None

