from django.urls import path
from . import views
from django.shortcuts import redirect

urlpatterns = [
   
    path('', lambda request: redirect('login')),
    # مسیر آپلود فایل
    path('upload/', views.upload_file, name='upload'),
    # مسیر لیست فایل‌های کاربر
    path('files/', views.file_list, name='file_list'),
]
