from django.db import models
from post.models import Post


class Category(models.Model):
    name = models.CharField(max_length=255)


    def __str__(self) -> str:
        return self.name



class PostImage(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='post_images/')


    def __str__(self) -> str:
        return str(self.post)