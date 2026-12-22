from django.shortcuts import render
from .models import Food,Category
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import FoodSerializer,CategorySerializer

@api_view(["GET"])
def allfood(request):
    food_data=Food.objects.all()
    FoodSerializer_obj=FoodSerializer(food_data,many=True)
    food_json_data=FoodSerializer_obj.data
    return Response(food_json_data)

@api_view(["GET"])
def singlefood(request,id):
    food_data=Food.objects.get(id=id)
    FoodSerializer_obj=CategorySerializer(food_data,many=False)
    food_json_data=FoodSerializer_obj.data
    return Response(food_json_data)

@api_view(["DELETE"])
def deletefood(request,id):
    data=Food.objects.get(id=id)
    data.delete()
    return Response("Food have been deleted")

@api_view(["POST"])
def addfood(request):
    print(request.data)
    FoodSerializer_obj=FoodSerializer(data=request.data)
    print(FoodSerializer_obj.is_valid())
    if FoodSerializer_obj.is_valid():
        FoodSerializer_obj.save()
        return Response("food has been added")
    return Response(FoodSerializer_obj.errors)

@api_view(["PUT"])
def updatefood(request,id):
    print(request.data)
    Food_obj=Food.objects.get(id=id)
    FoodSerializer_obj=FoodSerializer(data=request.data,instance=Food_obj,partial=False)
    print(FoodSerializer_obj.is_valid())
    if Food_obj.is_valid():
        FoodSerializer_obj.save()
        return Response("food has been updated")
    return Response(FoodSerializer_obj.errors)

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
def addcategory(request):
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
