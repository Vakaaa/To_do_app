"""
URL configuration for To_do_app project.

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
from main_frame.views import main_frame,delete_task,make_important,add_task,done
from login.views import login1,register,logout1

app_name='To_do_app'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',main_frame,name='main'),
    path('login/',login1,name='login'),
    path('logout/',logout1,name='logout'),
    path('register/',register,name='register'),
    path('tasks/<int:pk>/delete/',delete_task,name='delete'),
    path('tasks/<int:pk>/important/',make_important,name="important"),
    path('tasks/add/',add_task,name="add"),
    path('tasks/<int:pk>/done/',done,name="done")
]
