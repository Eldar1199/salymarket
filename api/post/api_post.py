from django.contrib.auth import get_user_model
from category.models import Category
from post.models import Post
from django.db.models import F
from django.shortcuts import get_object_or_404


User = get_user_model()

def create_post_api(data):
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


def get_post_api(post_id):
    Post.objects.filter(id=post_id).update(views=F('views') + 1)
    post = get_object_or_404(Post, id=post_id)
    return post

def list_post_api():
    posts = Post.objects.all()
    return posts


def update_post_api(post_id, data):
    post = get_object_or_404(Post, id=post_id)
    update_data = data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(post, field, value)
    post.save()
    return post