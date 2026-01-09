from django.db import models

class CategoryDB(models.Model):
    Category_Name = models.CharField(max_length=100, null=True, blank=True)

    Description=models.CharField(max_length=100,null=True,blank=True)

    Category_Image = models.ImageField(upload_to="category_images/", blank=True, null=True)

class DistrictDB(models.Model):
    District_Name=models.CharField(max_length=100, null=True, blank=True)
    Place_Name=models.CharField(max_length=100, null=True, blank=True)
    Category=models.CharField(max_length=100, null=True, blank=True)
    Description=models.CharField(max_length=100, null=True, blank=True)
    Package_Prize=models.IntegerField(null=True,blank=True)
    Cover_Image=models.ImageField(upload_to="place_images/",blank=True,null=True)


class foodcategoryDb(models.Model):
    Category_Food = models.CharField(max_length=100, null=True, blank=True)

    Image_Food = models.ImageField(upload_to="food_cat_images/",blank=True,null=True)

class FoodDb(models.Model):
    Food_Name = models.CharField(max_length=100, null=True, blank=True)
    Food_Category = models.CharField(max_length=100, null=True, blank=True)
    Food_Description = models.CharField(max_length=100, null=True, blank=True)
    Food_Image = models.ImageField(upload_to="food_images/",blank=True,null=True)


# Create your models here.
