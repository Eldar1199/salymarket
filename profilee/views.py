from .models import Profile
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import ProfileSerializer
from rest_framework.viewsets import ModelViewSet
from django.shortcuts import get_object_or_404

class CreateProfileView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = ProfileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response('Profile создан')
        

class ProfileView(APIView):
    def get(self, request):
        queryset = Profile.objects.all()
        serializer = ProfileSerializer(queryset, many=True)
        return Response(serializer.data)




class TestView(APIView):
    def get(self, request, id):
        instance = Profile.objects.get(id=id)
        serializer = ProfileSerializer(instance)
        return Response(serializer.data)
