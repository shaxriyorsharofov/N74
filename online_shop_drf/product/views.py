from django.shortcuts import render
from .models import Product
from .serilizer import ProductSerializer
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.exceptions import ValidationError
from shared.permissions import IsSellerOrManager, IsOwnerOrManager, IsManager
from rest_framework.response import Response
from rest_framework import permissions
# Create your views here.


class CreateProduct(APIView):
    permission_classes = [IsSellerOrManager]
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "msg": "Product created",
                'status': status.HTTP_201_CREATED,
                'product': serializer.data
            })
        raise ValidationError({ 
                            "error": serializer.errors,
                            "status": status.HTTP_400_BAD_REQUEST
                            })

class DetailProduct(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request, pk):
        product = Product.objects.prefetch_related('views', 'comments').filter(pk=pk).first()
        if not product:
            raise ValidationError({ 
                            "msg": "Product not found",
                            "status": status.HTTP_404_NOT_FOUND
                            })
        serializer = ProductSerializer(product)
        return Response({
                "msg": "Product",
                'status': status.HTTP_200_OK,
                'product': serializer.data
            })
        
        
        
class ListProduct(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        product = Product.objects.prefetch_related('views', 'comments').filter(is_deleted=False)
        serializer = ProductSerializer(product, many=True)
        return Response({
                "msg": "Products",
                'status': status.HTTP_200_OK,
                'products': serializer.data
            })
        


class UpdateProduct(APIView):
    permission_classes = [IsOwnerOrManager]
    def get(self, request, pk):
        
        product = Product.objects.filter(pk=pk).first()
        if not product:
            raise ValidationError({ 
                            "msg": "Product not found",
                            "status": status.HTTP_404_NOT_FOUND
                            })
        serializer = ProductSerializer(instance = product, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({
                "msg": "Product updated",
                'status': status.HTTP_200_OK,
                'product': serializer.data
            })


class DeactiveProduct(APIView):
    permission_classes = [IsOwnerOrManager]
    def get(self, request, pk):
        
        product = Product.objects.filter(pk=pk).first()
        if not product:
            raise ValidationError({ 
                            "msg": "Product not found",
                            "status": status.HTTP_404_NOT_FOUND
                            })
        
        product.is_deleted = True
        product.save()
        
        return Response({
                "msg": "deactive product",
                'status': status.HTTP_200_OK,
            })
        
        
        
class ActiveProduct(APIView):
    permission_classes = [IsOwnerOrManager]
    def get(self, request, pk):
        
        product = Product.objects.filter(pk=pk).first()
        if not product:
            raise ValidationError({ 
                            "msg": "Product not found",
                            "status": status.HTTP_404_NOT_FOUND
                            })
        
        product.is_deleted = False
        product.save()
        
        return Response({
                "msg": "Active product",
                'status': status.HTTP_200_OK,
            })
        
        
class DeleteProduct(APIView):
    permission_classes = [IsManager]
    def get(self, request, pk):
        
        product = Product.objects.filter(pk=pk).first()
        if not product:
            raise ValidationError({ 
                            "msg": "Product not found",
                            "status": status.HTTP_404_NOT_FOUND
                            })
        
        product.delete()
        
        return Response({
                "msg": "product deleted",
                'status': status.HTTP_204_NO_CONTENT,
            })
        
        
