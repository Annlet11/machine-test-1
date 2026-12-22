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
def singlecategory(request,id):
    category_data=Category.objects.get(id=id)
    CategorySerializer_obj=CategorySerializer(category_data,many=False)
    category_json_data=CategorySerializer_obj.data
    return Response(category_json_data)

@api_view(["DELETE"])
def deletecategory(request,id):
    data=Category.objects.get(id=id)
    data.delete()
    return Response("category have been deleted")

@api_view(["POST"])
def addacategory(request):
    print(request.data)
    CategorySerializer_obj=CategorySerializer(data=request.data)
    print(CategorySerializer_obj.is_valid())
    if CategorySerializer_obj.is_valid():
        CategorySerializer_obj.save()
        return Response("category has been added")
    return Response(CategorySerializer_obj.errors)

@api_view(["PUT"])
def updatecategory(request,id):
    print(request.data)
    category_obj=Category.objects.get(id=id)
    CategorySerializer_obj=CategorySerializer(data=request.data,instance=category_obj,partial=False)
    print(CategorySerializer_obj.is_valid())
    if CategorySerializer_obj.is_valid():
        CategorySerializer_obj.save()
        return Response("category has been updated")
    return Response(CategorySerializer_obj.errors)
