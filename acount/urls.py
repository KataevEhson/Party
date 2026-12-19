from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('', create_user_acount_api_views),
    path('login', user_login_api_vievs),
    path('logout', user_logout)
]
