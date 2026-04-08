from .models import User

def create_user(validated_data):
    password = validated_data.pop('password')
    user = User.objects.create_user(password=password, **validated_data)
    return user