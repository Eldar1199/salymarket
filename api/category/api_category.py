from post.models import Post
from category.models import PostImage, Category


def upload_images(post_id, files):
    post = Post.objects.get(id=post_id)
    list_ = []
    for f in files:
        print(f)
        img = PostImage.objects.create(post=post, image=f)
        list_.append(img)
    return list_


def get_category():
    return Category.objects.all()