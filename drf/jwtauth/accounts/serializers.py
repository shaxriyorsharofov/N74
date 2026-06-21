from rest_framework import serializers
from .models import CustomUser
from rest_framework.exceptions import ValidationError

class SignUpSerializer(serializers.ModelSerializer):
    conf_pass = serializers.CharField(write_only = True)
    password = serializers.CharField(write_only = True)
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password', 'conf_pass']
        
        
    # def valudate(self, data):
    #     pass
    
    
    # def validate_email(self, email):
    #     pass
    
    # def validate_username(self, username):
    #     pass
    
    def create(self, validated_data):
        validated_data.pop('conf_pass')
        user = CustomUser(username=validated_data['username'], email=validated_data['email'], password=validated_data['password'])
        user.set_password(validated_data['password'])
        user.save()
        
        validated_data['user'] = user
        return validated_data
    
    
        
class LoginSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True)
    username = serializers.CharField(write_only=True)
    
    