import uuid
from ninja import Router, Form
from .schema import PostSchemaIn, PostSchemaOut, PostPutPatchSchema
from category.models import Category
from django.contrib.auth import get_user_model
from .models import Post
from django.shortcuts import get_object_or_404
from django.db.models import F
from typing import List


User = get_user_model()
router = Router()


@router.post('/create', response=PostSchemaOut)
def create_post(request, data: PostSchemaIn):
    try:
        user = User.objects.get(id=data.owner_id)
    except User.DoesNotExist:
        return {'error': 'Такого пользователя не существует'}
    
    try:
        category = Category.objects.get(id=data.category_id)
    except Category.DoesNotExist:
        return {'error': "Такой категории не существует"}
    
    post = Post.objects.create(
        title=data.title,
        description=data.description,
        category=category,
        owner=user,
        currency=data.currency or 'KGS',
        condition=data.condition or 'new',
        price=data.price,
    )
    return post




@router.get('/retrieve/{post_id}', response=PostSchemaOut)
def get_post(request, post_id: uuid.UUID):
    Post.objects.filter(id=post_id).update(views=F('views') + 1)
    post = get_object_or_404(Post, id=post_id)
    return post


@router.get('/list-post', response=List[PostSchemaOut])
def list_post(request):
    posts = Post.objects.all()
    return posts


@router.api_operation(['PUT', 'PATCH'], '/change/{post_id}', response=PostSchemaOut)
def change_post(request, post_id: uuid.UUID, data: PostPutPatchSchema):
    post = get_object_or_404(Post, id=post_id)
    update_data = data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(post, field, value)
    post.save()
    return post



@router.delete('/delete/{post_id}')
def delete_post(request, post_id: uuid.UUID):
    get_object_or_404(Post, id=post_id).delete()
    return 'Удалено'
