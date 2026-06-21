from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.exceptions import ValidationError
from .models import Product
from .models import Product
from django.http import HttpResponse
from .serializers import ProductSerializer
from rest_framework.views import APIView
from django.db.models import Q
# Create your views here.



class ProductCreateListView(APIView):
    def post(self, request):
        
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()        
        return Response({
            "message": "Product created", 
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)
    
    def get(self, request):
        params = request.query_params
        title = params.get('title')
        price = int(params.get('price'))
        produts = Product.objects.filter(Q(title__icontains=title) | Q(price__lte=price)) 
        serializer = ProductSerializer(produts, many=True)
        return Response({
            "message": "Products", 
            'count': len(produts),
            'data': serializer.data
        }, status=status.HTTP_200_OK)
        
    


# class ProductDetailUpdateDestroyView(APIView):
    # def get(self, request, id):
    #     product = Product.objects.filter(id=id).first()
    #     if not product:
    #         raise ValidationError({"message": 'product not found'})
        
    #     serializer = ProductSerializer(product)
        
    #     return Response({
    #         "message": "detail", 
    #         'data':serializer.data
    #     }, status=status.HTTP_200_OK)
        
    # def put(self, request, id):
    #     product = Product.objects.filter(id=id).last()
    #     if not product:
    #         raise ValidationError({"message": 'product not found'})
        
    #     serializer = ProductSerializer(product, data=request.data)
    #     if serializer.is_valid():
    #         serializer.save()
        
    #     return Response({
    #         "message": "updated", 
    #         'data':serializer.data
    #     }, status=status.HTTP_200_OK)
        
    
    # def patch(self, request, id):
    #     product = Product.objects.filter(id=id).last()
    #     if not product:
    #         raise ValidationError({"message": 'product not found'})
        
    #     serializer = ProductSerializer(
    #     product,
    #     data=request.data,
    #     partial=True
    # )        
    #     if serializer.is_valid():
    #         serializer.save()
        
    #     return Response({
    #         "message": "updated", 
    #         'data':serializer.data
    #     }, status=status.HTTP_200_OK)
    
    # def delete(self, request, id):
    #     product = Product.objects.filter(id=id).last()
    #     if not product:
    #         raise ValidationError({"message": 'product not found'})
        
    #     product.delete()
    #     return Response({
    #         "message": "deleted", 
    #     }, status=status.HTTP_200_OK)
        
    





# @api_view(["POST", "GET"])
# def create_list(request):
#     if request.method == 'POST':
#         serializer = ProductSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()        
#         return Response({
#             "message": "Product created", 
#             'data': serializer.data
#         }, status=status.HTTP_201_CREATED)
        
#     elif request.method == 'GET':
#         produts = Product.objects.all() 
#         serializer = ProductSerializer(produts, many=True)
#         return Response({
#             "message": "Products", 
#             'count': len(produts),
#             'data': serializer.data
#         }, status=status.HTTP_200_OK)
        
    

# @api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# def update_delet_detail(request, id): 
#     if request.method == 'GET':  
#         product = Product.objects.filter(id=id).last()
#         if not product:
#             raise ValidationError({"message": 'product not found'})
        
#         serializer = ProductSerializer(product)
        
#         return Response({
#             "message": "detail", 
#             'data':serializer.data
#         }, status=status.HTTP_200_OK)
        
#     elif request.method in ['PUT' , "PATCH"]:  
#         product = Product.objects.filter(id=id).last()
#         if not product:
#             raise ValidationError({"message": 'product not found'})
        
#         serializer = ProductSerializer(instance=product, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
        
#         return Response({
#             "message": "updated", 
#             'data':serializer.data
#         }, status=status.HTTP_200_OK)
        
#     elif request.method == 'DELETE':  
#         product = Product.objects.filter(id=id).last()
#         if not product:
#             raise ValidationError({"message": 'product not found'})
        
#         product.delete()
#         return Response({
#             "message": "deleted", 
#         }, status=status.HTTP_200_OK)

