from django.db import models
from django.forms import CharField, EmailField


class ContactDb(models.Model):
    First_Name=models.CharField(max_length=100,null=True,blank=True)
    Last_Name=models.CharField(max_length=100,null=True,blank=True)
    Email_ID=models.EmailField(max_length=100,null=True,blank=True)
    User_Description=models.CharField(max_length=100,null=True,blank=True)

class RegistrationDB(models.Model):
    User_Name=models.CharField(max_length=100,null=True,blank=True)
    User_Email=models.EmailField(max_length=100,null=True,blank=True)
    Password=models.CharField(max_length=100,null=True,blank=True)
    Confirm_Password=models.CharField(max_length=100,null=True,blank=True)
class CartDb(models.Model):
    Name_User=models.CharField(max_length=100,null=True,blank=True)
    Name_Place=models.CharField(max_length=100,null=True,blank=True)
    Prize_Package=models.IntegerField(null=True,blank=True)
    Number_Person=models.IntegerField(null=True,blank=True)
    Prize_Total=models.IntegerField(null=True,blank=True)
    Image_Place=models.ImageField(upload_to="Cart_Images/",null=True,blank=True)
class Orderdb(models.Model):
    Name=models.CharField(max_length=100,null=True,blank=True)
    Email=models.EmailField(null=True,blank=True)
    Mobile=models.IntegerField(null=True,blank=True)
    Destination=models.CharField(max_length=100,null=True,blank=True)
    Date=models.DateField(null=True,blank=True)
    Persons=models.IntegerField(null=True,blank=True)
    Amount=models.IntegerField(null=True,blank=True)



# Create your models here.
