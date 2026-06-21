from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.exceptions import ValidationError
from products.models import Product
from django.http import HttpResponse
from products.serializers import ProductSerializer
from rest_framework.views import APIView
from rest_framework.viewsets import ViewSet, ModelViewSet
from django.shortcuts import get_object_or_404


class CRUDProduct(ViewSet):
    
    @staticmethod
    def get_object(id):
        return get_object_or_404(Product, id)
    
    def list(self, request):
        proructs = Product.objects.all()
        serializer = ProductSerializer(proructs, many=True)
        
        return Response({
            'qwef':'weqrgfwerg'
        })
        
    def detail():
        pass
    
    def update():
        pass
    
    def partial_update():
        pass
    
    def destroy():
        pass
        
        
