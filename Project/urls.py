"""
URL configuration for Project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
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
    path('login/',login),
    path('adminhome/',adminhome),
    path('user_dashboard/',user_dashboard),
    path('autherror/',autherror),
    path('logout/',logout),
]
