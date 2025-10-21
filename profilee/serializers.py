from rest_framework import serializers
from .models import Profile



class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'user', 'bio']


class TestProfileSerializer(serializers.Serializer):
    def create(self, validated_data):
        return Profile.objects.create(**validated_data)
    

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
    

class GetOrCreateSerializer(serializers.Serializer):
    def get_or_create1(self, validated_data):
        return Profile.objects.get_or_create(**validated_data)