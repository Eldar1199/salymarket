from django.urls import path, include
from .views import PostViewSet


urlpatterns = [
    path('post/', PostViewSet.as_view({'get': 'list'}), name='post')
]
