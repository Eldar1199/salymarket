import uuid
from ninja import Router
from typing import List
from ninja import File
from ninja.files import UploadedFile
from .models import PostImage
from post.models import Post

router = Router()

@router.post('/{post_id}/upload-images')
def upload_post_images(request, post_id: uuid.UUID, files: List[UploadedFile] = File(...)):
    post = Post.objects.get(id=post_id)
    for f in files:
        PostImage.objects.create(post=post, image=f)
    return {'uploaded': len(files)}