from django.urls import path, include
from .views import ProfileView, CreateProfileView, TestView


urlpatterns = [
    path('newprof/', CreateProfileView.as_view(), name='createprof'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('testget/<int:id>/', TestView.as_view(), name='GetProf')
]