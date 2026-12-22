from django.shortcuts import render
from .models import Food,Category
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import FoodSerializer,CategorySerializer

@api_view(["GET"])
def allcategory(request):
    category_data=Category.objects.all()
    CategorySerializer_obj=CategorySerializer(category_data,many=True)
    category_json_data=CategorySerializer_obj.data
    return Response(category_json_data)

@api_view(["GET"])
def single(request,id):
    category_data=Category.objects.get(id=id)
    CategorySerializer_obj=CategorySerializer(category_data,many=True)
    category_json_data=CategorySerializer_obj.data
    return Response(category_json_data)
