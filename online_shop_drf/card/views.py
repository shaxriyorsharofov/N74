from django.shortcuts import render
from .models import Card, CardItem
from rest_framework.views import APIView
from product.models import Product
from rest_framework import status
from rest_framework.exceptions import ValidationError
from shared.permissions import IsSellerOrManager, IsOwnerOrManager, IsManager, IsOrdinaryUser
from rest_framework.response import Response
from rest_framework import permissions



class CreateCardItem(APIView):
    permission_classes = [IsOrdinaryUser]
    def post(self, request):
        card, _ = Card.objects.get_or_create(user=request.user)
        
        product = self.request.data.get('product')
        count = self.request.data.get('count')
        
        current_product = Product.objects.filter(id=product).first()
        if not current_product:
            return Response({
                    'msg': 'Product not found',
                    'status': status.HTTP_404_NOT_FOUND
                })
            
        if current_product.quantitty < count:
                raise ValidationError({
                    'msg': f'Bizda bu maxsulotdan {current_product.quantitty} ta qolgan',
                    'status': status.HTTP_400_BAD_REQUEST
                })
        
        current_product.quantitty -= count
        
        if current_product.quantitty == 0:
            current_product.is_active = False
            
        current_product.save()
    
        
        product_card = CardItem.objects.filter(card=card, product=product).first()
        if product_card:
            product_card.count += count
            product_card.save()
            return Response({
                    'msg': 'Product count update',
                    'status': status.HTTP_201_CREATED
                })
        
        CardItem.objects.create(card=card, prorduct=product, count=count)
        
        
        
        return Response({
            'msg': 'Product add to card',
            'status': status.HTTP_201_CREATED
        })
        

class CreateCardItem(APIView):
    permission_classes = [IsOrdinaryUser]
    def post(self, request):
        card, _ = Card.objects.get_or_create(user=request.user)
        
        product = self.request.data.get('product')
        count = self.request.data.get('count')
        
        
        product_card = CardItem.objects.filter(card=card, product=product).first()
        if product_card:
            product_card.count += count
            product_card.save()
            return Response({
                    'msg': 'Product count update',
                    'status': status.HTTP_201_CREATED
                })
                
            
            
        
        
        CardItem.objects.create(card=card, prorduct=product, count=count)
        
        
        
        return Response({
            'msg': 'Product add to card',
            'status': status.HTTP_201_CREATED
        })       
        
        
class UpdateCardItem(APIView):
    
