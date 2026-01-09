from django.urls import path
from KeralaApp import views
from KeralaApp.views import food_category

urlpatterns=[
    path('index/',views.index_page,name="index"),
    path('add_category/',views.add_categories,name="add_category"),
    path('save_category/', views.save_category, name="save_category"),
    path('display_category/', views.display_category, name="display_category"),
    path('edit_category/<int:c_id>/', views.edit_category, name="edit_category"),
    path('update_category/<int:c_id>/', views.update_category, name="update_category"),
    path('delete_category/<int:ca_id>/',views.delete_category,name="delete_category"),



    path('add_place/',views.add_place,name="add_place"),
    path('save_place/',views.save_place,name="save_place"),
    path('display_place/', views.display_place, name="display_place"),
    path('edit_place/<int:d_id>/', views.edit_place, name="edit_place"),
    path('update_place/<int:d_id>/', views.update_place, name="update_place"),
    path('delete_place/<int:dis_id>/', views.delete_place, name="delete_place"),

    path('food_cat',views.food_category,name="food_cat"),
    path('add_food/',views.add_food,name="add_food"),
    path('save_food_categories/', views.save_food_categories, name="save_food_categories"),
    path('display_food_category/', views.display_food_category, name="display_food_category"),
    path('edit_food_category/<int:food_id>',views.edit_food_category,name="edit_food_category"),
    path('update_food_category/<int:food_id>', views.update_food_category, name="update_food_category"),
    path('delete_food_category/<int:f_id>', views.delete_food_category, name="delete_food_category"),

    path('save_food/',views.save_food,name="save_food"),
    path('display_food/',views.display_food,name="display_food"),
    path('edit_food/<int:taste_id>', views.edit_food, name="edit_food"),
    path('update_food/<int:taste_id>', views.update_food, name="update_food"),
    path('delete_food/<int:ta_id>', views.delete_food, name="delete_food"),

    path('messages/', views.view_messages, name="messages"),
    path('admin_login/', views.admin_login, name="admin_login"),
    path('admin_signin/',views.admin_signin,name="admin_signin"),
    path('admin_logout/',views.admin_logout,name="admin_logout"),

]