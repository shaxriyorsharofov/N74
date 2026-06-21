from django.shortcuts import render
from .serializer import SignUpSerializer, LoginSerializer, ProfileSerializer, ProfileUpdateSerializer
from .models import CustomUser
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser, IsAuthenticatedOrReadOnly
from .permissions import IsOwnerOrAdminOrReadOnly
# Create your views here.

class SignUpView(APIView):
    def post(self, request):
        serializer = SignUpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {
                'message': "sign-up",
                'data': serializer.data,
                'status': status.HTTP_201_CREATED
            }
        )
        



class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = authenticate(username=serializer.validated_data['username'], password=serializer.validated_data['password'])
        if not user:
            raise ValidationError({
                'message': 'Login yoki parol xato',
                'status': status.HTTP_400_BAD_REQUEST
            })
        
        token, created = Token.objects.get_or_create(user=user)

        
        return Response(
            {
                'message': "login",
                'token': str(token.key),
                'status': status.HTTP_201_CREATED
            }
        )
        

class ProfileView(APIView):
    permission_classes = [IsOwnerOrAdminOrReadOnly]
    
    
    def get(self, request):
        user = request.user
        serializer = ProfileSerializer(user)
        return Response(
            {
                'message': "profile",
                'data': serializer.data,
                'status': status.HTTP_200_OK
            }
        )
        
        
class ProfileUpdateView(APIView):
    permission_classes = [IsAuthenticated]
    def patch(self, request):
        user = request.user
        serializer = ProfileUpdateSerializer(instance=user, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                'message': "profile updated",
                'data': serializer.data,
                'status': status.HTTP_200_OK
            }
        )
        
        
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        request.user.auth_token.delete()

        return Response(
            {
                'message': "logout",
                'status': status.HTTP_200_OK
            }
        )
        


        
