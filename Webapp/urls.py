from django.urls import path
from . import views
urlpatterns=[
    path('home_temp/',views.home_page,name="home_temp"),
    path('about_page/',views.about_pages,name="about_page"),
    path('filtered/<place_category>/', views.filtered_place, name="filtered"),
    path('contact/', views.contact_page, name="contact"),
    path('save_contact/', views.save_contact, name="save_contact"),

    path('places/', views.place_explore, name="places"),
    path('single/<int:place_id>/', views.single_place, name="single"),
    path('signup/', views.sign_up, name="signup"),
    path('save_signup/', views.save_signup, name="save_signup"),


    path('taste/<food_items>/',views.adding_tastes,name="taste"),
    path('single_taste/<int:t_id>/',views.single_food,name="single_taste"),

    path('sign_in/', views.sign_in, name="sign_in"),
    path('user_login/',views.user_login,name="user_login"),
    path('logout/',views.user_logout,name="logout"),

    path('checkout/', views.check_out, name="checkout"),
    path('save_checkout/', views.save_check_out, name="save_checkout"),

    path('cart/', views.cart_page, name="cart"),
    path('save_cart/', views.save_cart, name="save_cart"),
    path('remove_cart/<int:cart_id>/', views.remove_cart, name="remove_cart"),
    path('payment/',views.payment,name="payment")

]