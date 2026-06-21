from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.exceptions import ValidationError
from products.models import Product
from django.http import HttpResponse
from products.serializers import ProductSerializer
from rest_framework.generics import GenericAPIView
from django.shortcuts import get_object_or_404



class ProductCreateListView(GenericAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'message': 'Product created',
            'status': status.HTTP_201_CREATED
        })
        
    def get(self, request):
        serializer = self.get_serializer(self.get_queryset(), many=True)
        
        return Response({
            'message': 'Products',
            'data': serializer.data,
            'status': status.HTTP_201_CREATED
        })
        
class ProductUpdateDeleteDetailView(GenericAPIView):
    serializer_class = ProductSerializer

    def get_object(self, id):
        return get_object_or_404(Product, id=id)
        
    def get(self, request, id):
        
        serializer = self.get_serializer(self.get_object(id))
        
        return Response({
            'message': 'detail',
            'data': serializer.data,
            'status': status.HTTP_201_CREATED
        })
        
    def patch(self, request, id):
        serializer = self.get_serializer(self.get_object(id), data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'message': 'update',
            'data': serializer.data,
            'status': status.HTTP_201_CREATED
        })
        
        
    def put(self, request, id):
        serializer = self.get_serializer(self.get_object(id), data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response({
            'message': 'update',
            'data': serializer.data,
            'status': status.HTTP_201_CREATED
        })
        
    def delete(self, request, id):
        product = self.get_object(id)
        product.delete()
        
        return Response({
            'message': 'deleted',
            'status': status.HTTP_201_CREATED
        })