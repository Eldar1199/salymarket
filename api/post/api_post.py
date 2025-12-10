import uuid
from ninja import Router, Form, Query
from api.post.schemas.schema_post import PostSchemaIn, PostSchemaOut, PostPutPatchSchema, PostAndCategorySchema, PostFilterSchema
from django.contrib.auth import get_user_model
from post.models import Post
from django.shortcuts import get_object_or_404
from typing import List
from post.services import create_post_api, get_post_api, list_post_api, update_post_api

User = get_user_model()
router = Router()


@router.post('/create', response=PostSchemaOut)
def create_post(request, data: PostSchemaIn):
    return create_post_api(data=data)


@router.get('/retrieve/{post_id}', response=PostSchemaOut)
def get_post(request, post_id: uuid.UUID):
    return get_post_api(post_id)


@router.get('/list-post', response=List[PostSchemaOut])
def list_post(request):
    return list_post_api()


@router.api_operation(['PUT', 'PATCH'], '/change/{post_id}', response=PostSchemaOut)
def change_post(request, post_id: uuid.UUID, data: PostPutPatchSchema):
    return update_post_api(post_id, data)



@router.delete('/delete/{post_id}')
def delete_post(request, post_id: uuid.UUID):
    get_object_or_404(Post, id=post_id).delete()
    return 'Удалено'







from django.db.models import Q
from django.db import connection, reset_queries


@router.get("/post/filter", response=List[PostAndCategorySchema])
def list_posts(request, filters: Query[PostFilterSchema]):
    return filters.filter(Post.objects.all())


# reset_queries()
# for q in connection.queries:
#     print(q['sql'], q['time'])

