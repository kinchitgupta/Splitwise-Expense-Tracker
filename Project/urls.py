from django.contrib import admin
from django.urls import path
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('user_reg/',user_reg),
    path('edit_user/',edit_user),
    path('admin_reg/',admin_reg),
    path('create_group/',create_group),
    path('create_group1/',create_group1),
    path('update_group/',update_group),
    path('update_group1/',update_group1),
    path('del_group/',del_group),
    path('join_group/',join_group),
    path('group_dashboard/<int:group_id>/',group_dashboard),
    path('group_dashboard/add_expense/',add_expense),
    path('group_dashboard/add_expense1/',add_expense1),
    path('group_dashboard/payment/',payment),
    path('group_dashboard/payment1/',payment1),
    path('login/',login),
    path('adminhome/',adminhome),
    path('user_dashboard/',user_dashboard),
    path('autherror/',autherror),
    path('logout/',logout),
]
