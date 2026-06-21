from rest_framework import serializers
from .models import CardItem



class CardSerializer(serializers.ModelSerializer):
    class Meta:
        model = CardItem
        fields = '__all__'