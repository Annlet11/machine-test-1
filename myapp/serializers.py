from rest_framework import serializers
from .models import Food,Category
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        field="__all__"
class FoodSerializer(serializers.ModelSerializer):
    class Meta:
        model=Food
        field="__all__"