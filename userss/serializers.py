from rest_framework import serializers 
from .models import User  
from .services import create_user

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id','username','email','password','role']

    def create(self, validated_data):
        return create_user(validated_data)


class Loginserializer(serializers.Serializer):
    username = serializers.CharField(max_length=50)
    password = serializers.CharField()