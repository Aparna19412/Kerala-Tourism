

from django.core.files.storage import FileSystemStorage
from django.shortcuts import render,redirect
from django.utils.datastructures import MultiValueDictKeyError

from KeralaApp.models import CategoryDB, DistrictDB, foodcategoryDb, FoodDb
from Webapp.models import ContactDb
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib import messages


def index_page(request):
    district=DistrictDB.objects.count()
    category=CategoryDB.objects.count()
    contact=ContactDb.objects.count()
    return render(request,"index.html",{'district':district,
                                        'category':category,
                                        'contact':contact})
def add_categories(request):
    return render(request,"Add_Category.html")
def save_category(request):
    if request.method == "POST":
        category_name=request.POST.get('d_name')
        description=request.POST.get('d_des')
        cover_image = request.FILES['d_profile']

        obj=CategoryDB(Category_Name=category_name,Description=description,Category_Image=cover_image)
        obj.save()
        messages.success(request,"Category saved successfully..!")
        return redirect(add_categories)
def display_category(request):
    category=CategoryDB.objects.all()
    return render(request,"Display_Category.html",{'category':category})
def edit_category(request,c_id):
    category=CategoryDB.objects.get(id=c_id)
    return render(request,"Edit_Category.html",{'category':category})
def update_category(request,c_id):
    if request.method == "POST":
        category_name=request.POST.get('d_name')
        description=request.POST.get('d_des')
        cover_image = request.FILES['d_profile']
        try:
            image = request.FILES["d_profile"]
            fs = FileSystemStorage()
            file = fs.save(image.name, image)

        except MultiValueDictKeyError:
            file = CategoryDB.objects.get(id=c_id).Cover_Image
        CategoryDB.objects.filter(id=c_id).update(Category_Name=category_name,Description=description,Category_Image=cover_image)
        return redirect(display_category)
def delete_category(request,ca_id):
    data=CategoryDB.objects.filter(id=ca_id)
    data.delete()
    messages.success(request, "Data deleted successfully..!")

    return redirect(display_category)





def add_place(request):
    categories=CategoryDB.objects.all()
    return render(request,"Add_places.html",{'categories':categories})
def save_place(request):
    if request.method== "POST":
        district=request.POST.get('dis_name')
        place=request.POST.get('p_name')
        category= request.POST.get('placeCategory')
        description= request.POST.get('p_des')
        prize= request.POST.get('p_price')
        image = request.FILES['p_profile']
        obj=DistrictDB(District_Name=district,
                       Place_Name=place,
                       Category=category,
                       Description=description,
                       Package_Prize=prize,
                       Cover_Image=image)
        obj.save()
        messages.success(request,"Destination saved successfully..!")

        return redirect(add_place)
def display_place(request):
    data=DistrictDB.objects.all()
    return render(request,"Display_places.html",{'data':data})
def edit_place(request,d_id):
    district=DistrictDB.objects.get(id=d_id)
    categories=CategoryDB.objects.all()
    return render(request,"Edit_place.html",{'district':district,'categories':categories})
def update_place(request,d_id):
    if request.method== "POST":
        district=request.POST.get('dis_name')
        place=request.POST.get('p_name')
        category= request.POST.get('placeCategory')
        description= request.POST.get('p_des')
        prize= request.POST.get('p_price')
        image = request.FILES['p_profile']
        try:
            image = request.FILES["p_profile"]
            fs = FileSystemStorage()
            file = fs.save(image.name, image)

        except MultiValueDictKeyError:
            file = DistrictDB.objects.get(id=d_id).Cover_Image
        DistrictDB.objects.filter(id=d_id).update(
            District_Name=district,
            Place_Name=place,
            Category=category,
            Description=description,
            Package_Prize=prize,
            Cover_Image=image)
        return redirect(display_place)
def delete_place(request,dis_id):
    data=DistrictDB.objects.filter(id=dis_id)
    data.delete()
    messages.success(request, "Place deleted successfully..!")

    return redirect(display_place)
def view_messages(request):
    data=ContactDb.objects.all()
    return render(request,"View_contact_messages.html",{'data':data})
def admin_login(request):
    return render(request,"Login.html")
def admin_signin(request):

        if request.method=="POST":
            un=request.POST.get('user')
            pswd=request.POST.get('pass')
            if User.objects.filter(username__contains=un).exists():
                data=authenticate(username=un,password=pswd)
                if data is not None:
                    login(request,data)
                    request.session['user']=un
                    request.session['pass']=pswd
                    return redirect(index_page)
                else:
                    return redirect(admin_login)


            else:
                return redirect(admin_login)
def admin_logout(request):
    del request.session['user']
    del request.session['pass']
    return redirect(admin_login)
def food_category(request):
    return render(request,"Food_Category.html")
def save_food_categories(request):
    if request.method == 'POST':
        name = request.POST.get('cat_name')
        image = request.FILES['cat_profile']

        obj = foodcategoryDb(Category_Food = name , Image_Food=image)
        obj.save()
        messages.success(request,"Category saved successfully..!")

        return redirect(food_category)


def display_food_category(request):
    data=foodcategoryDb.objects.all()
    return render(request,"Display_Food_Category.html",{'data':data})
def edit_food_category(request,food_id):
    food = foodcategoryDb.objects.get(id=food_id)
    return render(request,"Edit_food_categories.html",{'food':food})
def update_food_category(request,food_id):
    if request.method == 'POST':
        name = request.POST.get('cat_name')
        image = request.FILES['cat_profile']
        try:
            image = request.FILES['cat_profile']

            fs = FileSystemStorage()
            file = fs.save(image.name, image)

        except MultiValueDictKeyError:
            file = foodcategoryDb.objects.get(id=food_id).Image_Food
        foodcategoryDb.objects.filter(id=food_id).update(Category_Food = name , Image_Food=image)
        return redirect(display_food_category)
def delete_food_category(request,f_id):
    data=foodcategoryDb.objects.filter(id=f_id)
    data.delete()
    messages.success(request, "Category deleted successfully..!")

    return redirect(display_food_category)
def add_food(request):
    Foods=foodcategoryDb.objects.all()
    return render(request,"Add_food.html",{'Foods':Foods})
def save_food(request):
    if request.method == 'POST':
        f_name = request.POST.get('f_name')
        f_cat = request.POST.get('f_cat')
        f_desc = request.POST.get('f_des')
        f_image = request.FILES['f_img']
        obj = FoodDb(Food_Name = f_name ,Food_Category=f_cat,Food_Description=f_desc, Food_Image=f_image)
        obj.save()
        messages.success(request,"Food saved successfully..!")
        return redirect(add_food)
def display_food(request):
    taste=FoodDb.objects.all()
    return render(request,"Display_Food.html",{'taste':taste})
def edit_food(request,taste_id):
    Foods = foodcategoryDb.objects.all()

    food=FoodDb.objects.get(id=taste_id)
    return render(request,"Edit_Food.html",{'food':food,'Foods':Foods})
def update_food(request,taste_id):
    if request.method == 'POST':
        f_name = request.POST.get('f_name')
        f_cat = request.POST.get('f_cat')
        f_desc = request.POST.get('f_des')
        f_image = request.FILES['f_img']
        try:
            f_image = request.FILES['f_img']

            fs = FileSystemStorage()
            file = fs.save(f_image.name, f_image)


        except MultiValueDictKeyError:
            file = FoodDb.objects.get(id=taste_id).Food_Image
        FoodDb.objects.filter(id=taste_id).update(Food_Name=f_name, Food_Category=f_cat, Food_Description=f_desc, Food_Image=f_image)

        messages.success(request, "Details updated successfully..!")
        return redirect(display_food)
    # return redirect(display_food)
def delete_food(request,ta_id):
    data = FoodDb.objects.filter(id=ta_id)
    data.delete()
    messages.success(request, "Data deleted successfully..!")

    return redirect(display_food)











