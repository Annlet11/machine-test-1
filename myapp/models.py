from django.db import models

class Category(models.Model):
    category_name=models.CharField(max_length=30)
    category_id=models.AutoField(primary_key=True,null=True)
class Food(models.Model):
    food_id=models.AutoField(primary_key=True,null=True)
    food_name=models.CharField(max_length=20)
    food_price=models.IntegerField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    food_image=models.ImageField(upload_to="pic")