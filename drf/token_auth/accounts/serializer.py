from rest_framework import serializers
from .models import CustomUser
from rest_framework.exceptions import ValidationError
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token


class SignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, required=True)
    confirm_password = serializers.CharField(write_only = True, required=True)
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'username', 'email', 'password', 'confirm_password']
        extra_kwargs = {
            'confirm_password':{'write_only':True, "required": True}
        }
        
    
    def validate(self, data):
        
        password = data.get('password')
        confirm_password = data.get('confirm_password')
             
        if password != confirm_password:
            raise ValidationError({
                'message': 'Parollar mos emas',
                'status': status.HTTP_400_BAD_REQUEST
            })  
        
        return data
    
    def validate_username(self, value):
        if len(value) < 8:
             raise ValidationError({
                'message': 'Username uzunligi 8 tadan kam bolamsin',
                'status': status.HTTP_400_BAD_REQUEST
            }) 
        return value
        
        
    
    def create(self, validated_data):
        
        user = CustomUser(
            first_name = validated_data['first_name'],
            last_name = validated_data['last_name'],
            username = validated_data['username'],
            email = validated_data['email'],
        )
        user.set_password(validated_data['password'])
        
        user.save()
        
        return  validated_data
        
        

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True)
    
    def validate(self, attrs):
        username = attrs['username']
        password = attrs['password']
        
        if len(username) < 8:
            raise ValidationError({
                'message': 'Username 8 tadan kichik bolmasin',
                'status': status.HTTP_400_BAD_REQUEST
            })
        
        if len(password) < 5:
            raise ValidationError({
                'message': 'Parolda belgi va probil bolishi mumkin emas',
                'status': status.HTTP_400_BAD_REQUEST
            })
        
        return attrs


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'first_name', 'last_name', 'username', 'email']
        
        
class ProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'username', 'email']
        
        
class ChangePassword(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)
    
    def validate(self, attrs):
        username = attrs['username']
        password = attrs['password']
        
        if len(username) < 8:
            raise ValidationError({
                'message': 'Username 8 tadan kichik bolmasin',
                'status': status.HTTP_400_BAD_REQUEST
            })
        
        if len(password) < 5:
            raise ValidationError({
                'message': 'Parolda belgi va probil bolishi mumkin emas',
                'status': status.HTTP_400_BAD_REQUEST
            })
        
        return attrs
