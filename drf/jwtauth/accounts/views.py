from django.shortcuts import render
from .serializers import SignUpSerializer, LoginSerializer
from .models import CustomUser
from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

# Create your views here.

class SignUpView(GenericAPIView):
    serializer_class = SignUpSerializer
    
    def post(self, request):
        serializer = self.serializer_class(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    

class LoginView(GenericAPIView):
    serializer_class = LoginSerializer
    
    def post(self, request):
        serializer = self.serializer_class(data = request.data)
        serializer.is_valid(raise_exception=True)
        
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        
        
        user = authenticate(username=username, password=password)
        refresh_token = RefreshToken.for_user(user)
        
        resp = {
            'status': status.HTTP_200_OK,
            'msg': 'Login qilindi',
            'refresh_token': str(refresh_token),
            'access': str(refresh_token.access_token)
        }
        
        
        return Response(resp)


class PrifileView(GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        user = request.user
        
        return Response({
            'msg': 'Profile',
            'username': user.username,
            'email': user.email
        })
        
        
class ProfileUpdate():
    pass

class PasswordChange():
    pass


class TokenRefreshView(GenericAPIView):
    def get(self, request):
        refresh = request.data.get('refresh')
        
        refresh_token = RefreshToken(refresh)
        
        return Response({
            'msg':"new access token",
            'access': str(refresh_token.access_token)
        })
        