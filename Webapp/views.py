from django.shortcuts import render,redirect
from KeralaApp.models import CategoryDB, DistrictDB, FoodDb, foodcategoryDb
from Webapp.models import ContactDb, RegistrationDB, CartDb, Orderdb
from django.contrib import messages
import razorpay


# Create your views here.
def home_page(request):
    categories=CategoryDB.objects.all()
    foods = foodcategoryDb.objects.all()
    cart_total = 0
    uname=request.session.get('User_Name')
    if uname:
        cart_total = CartDb.objects.filter(Name_User=uname).count()



    return render(request,"Home.html",{'categories':categories,'cart_total':cart_total
                                       ,'foods':foods})
def about_pages(request):
    categories=CategoryDB.objects.all()
    foods = foodcategoryDb.objects.all()
    cart_total = 0
    uname = request.session.get('User_Name')
    if uname:
        cart_total = CartDb.objects.filter(Name_User=uname).count()


    return render(request,"About.html",{'categories':categories,'foods':foods,'cart_total':cart_total})
def filtered_place(request,place_category):
    categories = CategoryDB.objects.all()
    foods = foodcategoryDb.objects.all()
    cart_total = 0
    uname = request.session.get('User_Name')
    if uname:
        cart_total = CartDb.objects.filter(Name_User=uname).count()

    place=DistrictDB.objects.filter(Category=place_category)
    return render(request,"Filtered_places.html",{'place':place,'categories':categories,'cart_total':cart_total
                                       ,'foods':foods})
def contact_page(request):
    categories = CategoryDB.objects.all()
    foods = foodcategoryDb.objects.all()
    cart_total = 0
    uname = request.session.get('User_Name')
    if uname:
        cart_total = CartDb.objects.filter(Name_User=uname).count()
        return render(request,"Contact.html",{'categories':categories,'cart_total':cart_total
                                       ,'foods':foods})
def save_contact(request):
    if request.method == "POST":
        first_name=request.POST.get('first')
        last_name=request.POST.get('last')
        mail_Id=request.POST.get('email')
        message=request.POST.get('message')
        obj=ContactDb(First_Name=first_name,Last_Name=last_name,Email_ID=mail_Id,User_Description=message)
        obj.save()
        messages.warning(request, "We will contact you soon...!")

        return redirect(contact_page)
def place_explore(request):
    categories=CategoryDB.objects.all()

    districts=DistrictDB.objects.all()
    foods = foodcategoryDb.objects.all()
    cart_total = 0
    uname = request.session.get('User_Name')
    if uname:
        cart_total = CartDb.objects.filter(Name_User=uname).count()
    return render(request,"Places.html",{'districts':districts,
                                         'categories':categories,'foods':foods,'cart_total':cart_total})
def single_place(request,place_id):
    place=DistrictDB.objects.get(id=place_id)
    return render(request,"Single_place.html",{'place':place})


def adding_tastes(request,food_items):
    categories = CategoryDB.objects.all()
    foods = foodcategoryDb.objects.all()
    food = FoodDb.objects.filter(Food_Category=food_items)
    return render(request,"Filtered_Tastes.html",{'food':food,'foods':foods,
                                                  'categories':categories})
def single_food(requests,t_id):
    taste=FoodDb.objects.get(id=t_id)
    return render(requests,"Single_Food.html",{'taste':taste})

def sign_up(request):
    return render(request,"SignUp.html")

def save_signup(request):
    if request.method == "POST":
        name=request.POST.get('u_name')
        email=request.POST.get('u_email')
        pswd=request.POST.get('u_password')
        c_pswd=request.POST.get('u_c_password')
        obj=RegistrationDB(User_Name=name,User_Email=email,Password=pswd,Confirm_Password=c_pswd)
        if RegistrationDB.objects.filter(User_Name=name).exists():
            messages.warning(request,"User already exists...!")
            return redirect(sign_up)
        elif RegistrationDB.objects.filter(User_Email=email).exists():
            messages.warning(request,"User already exists...!")

            return redirect(sign_up)
        else:
            obj.save()
            return redirect(sign_in)


def sign_in(request):
    return render(request,"SignIn.html")
def user_login(request):
    if request.method == "POST":
        u_name=request.POST.get('username')
        paswd=request.POST.get('pass')
        if RegistrationDB.objects.filter(User_Name=u_name,Password=paswd).exists():
            request.session['User_Name']= u_name
            request.session['Password']= paswd
            return redirect(home_page)
        else:
            return redirect(sign_in)
    else:
        return redirect(sign_in)
def user_logout(request):
    request.session.flush()
    # del request.session['Password']
    return redirect('sign_in')


def check_out(request):
    uname = request.session.get('User_Name')
    if not uname:
        return redirect('sign_in')

    places = CartDb.objects.filter(Name_User=uname)

    sub_total = 0
    for i in places:
        sub_total += i.Prize_Total

    # Travel charge calculation (ONLY ONCE)
    if sub_total > 3500:
        travel_charge = 150
    elif sub_total > 1000:
        travel_charge = 50
    else:
        travel_charge = 300

    total_amount = sub_total + travel_charge

    return render(request, "CheckOut.html", {
        'places': places,
        'sub_total': sub_total,
        'travel_charge': travel_charge,
        'total_amount': total_amount
    })

def save_check_out(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        mob = request.POST.get('mobile')
        location = request.POST.get('destination')
        date = request.POST.get('date')
        people= request.POST.get('person')
        amount= request.POST.get('amount')


        obj = Orderdb(Name=name, Email=email, Mobile=mob, Destination=location, Date=date,
                      Persons=people,Amount=amount )
        obj.save()
        return redirect(payment)


def cart_page(request):
    uname = request.session.get('User_Name')
    if not uname:
        print("Session missing,Redirect to login")
        return redirect('sign_in')

    places = CartDb.objects.filter(Name_User=uname)
    # calculating total amount
    sub_total=0
    travel_charge=0
    total_amount=0
    for i in places:
        sub_total += i.Prize_Total
        if sub_total>3500:
            travel_charge=150
        elif sub_total > 1000:
            travel_charge = 50
        else:
            travel_charge = 300
        total_amount =sub_total+travel_charge

    return render(request, "Cart_Page.html", {'places': places,'sub_total':sub_total,
                                              'travel_charge':travel_charge,'total_amount':total_amount})




def save_cart(request):
    if 'User_Name' not in request.session:
        return redirect('sign_in')
    if request.method == 'POST':
        uname = request.POST.get('User_Name')
        place = request.POST.get('place_name')
        pkg = int(request.POST.get('package'))
        person = int(request.POST.get('members'))
        total = int(request.POST.get('t_price'))
        tour = DistrictDB.objects.filter(Place_Name=place).first()
        img = tour.Cover_Image if tour else None
        CartDb.objects.create(Name_User=uname, Name_Place=place, Prize_Package=pkg, Number_Person=person,
                     Prize_Total=total, Image_Place=img)

        messages.success(request, "Item Added Successfully..!")

        return redirect(home_page)
def remove_cart(request,cart_id):
    data=CartDb.objects.filter(id=cart_id)
    data.delete()
    messages.success(request, "Item removed Successfully..!")

    return redirect(cart_page)
def payment(request):
    categories = CategoryDB.objects.all()
    cart_total = 0
    uname = request.session.get('User_Name')
    if uname:
        cart_total = CartDb.objects.filter(Name_User=uname).count()

    cart = CartDb.objects.all()

    customer = Orderdb.objects.order_by('-id').first()
    payy = customer.Amount or 0
    amount = int(payy * 100)
    payy_str = str(amount)

    if request.method == "POST":
        order_currency = 'INR'
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({'amount': amount, 'currency': order_currency})

    return render(request, "Payment.html", {'cart': cart, 'payy_str': payy_str, 'category': categories
        , 'cart_total': cart_total})


