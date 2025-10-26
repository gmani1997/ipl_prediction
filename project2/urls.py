"""
URL configuration for project2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from .views import home, second, third
from django.conf.urls.static import static
from django.conf import  settings
import os
from app2.views import apphome, entered_app, course

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home'),
    path('second/',second,name='second'),
    path('third/',third,name='third'),
    path('apphome/',apphome,name='ss'),
    path('entered_app/',entered_app,name='enter'),
    path('courses/',course, name='courses offered'),
]

urlpatterns  += static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)