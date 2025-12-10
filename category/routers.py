import uuid
from ninja import Router
from typing import List
from ninja import File
from ninja.files import UploadedFile
from api.category.schemas.schema_category import CategorySchema, PostImageSchemaMessage, PostImageSchemaOut
from api.category.api_category import upload_images, get_category

router = Router()

@router.post('/upload-images/{post_id}', 
            response={
                200: List[PostImageSchemaOut], 
                404: PostImageSchemaMessage
                })
def upload_post_images(request, 
                       post_id: uuid.UUID, 
                       files: List[UploadedFile] = File(...)):
    try:
        result = upload_images(post_id, files)
        return 200, result
    except FileNotFoundError:
        return 404, {"message": "Неудалось загрузить файл"}


@router.get('/list-category', response=List[CategorySchema])
def get_list_category(request):
    cat = get_category()
    return cat