from django.test import TestCase

# Create your tests here.
# # ========== CRUD С VIEWSET ==========

# # views.py

# from rest_framework.viewsets import ModelViewSet
# from .models import Food
# from .serializers import FoodSerializer


# class FoodViewSet(ModelViewSet):
#     queryset = Food.objects.all()
#     serializer_class = FoodSerializer


# # urls.py

# from rest_framework.routers import DefaultRouter
# from .views import FoodViewSet

# router = DefaultRouter()
# router.register('food', FoodViewSet)

# urlpatterns = router.urls


# # ========== CRUD С GENERICS ==========

# # views.py

# from rest_framework import generics
# from .models import Food
# from .serializers import FoodSerializer


# # GET, POST
# class FoodListCreateView(generics.ListCreateAPIView):
#     queryset = Food.objects.all()
#     serializer_class = FoodSerializer


# # GET BY ID, PUT, PATCH, DELETE
# class FoodDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Food.objects.all()
#     serializer_class = FoodSerializer


# # urls.py

# from django.urls import path
# from .views import FoodListCreateView, FoodDetailView

# urlpatterns = [
#     path('food/', FoodListCreateView.as_view()),
#     path('food/<int:pk>/', FoodDetailView.as_view()),
# ]


# # ========== SERIALIZER ДЛЯ ОБОИХ ==========

# # serializers.py

# from rest_framework import serializers
# from .models import Food


# class FoodSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Food
#         fields = '__all__'





# from django.shortcuts import render
# from django.contrib.auth.models import User
# from django.contrib.auth import authenticate, login, logout
# from rest_framework.decorators import api_view
# from rest_framework.response import Response








# @api_view(['POST'])
# def create_accoun_api_vievs(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
#     password2 = request.data.get('password2')

#     if not username or not password or password != password2:
#         return Response({'message': 'Проверте все ато вы чтото не написали'})
    
#     user = User.objects.filter(username=username).exists()

#     if user:
#         return Response({'message': 'Такое имя уже ест'})

#     User.objects.create_user(username=username, password=password)

#     return Response({'message': 'Аккаунт создан'})
















# @api_view(['POST'])
# def user_login_api_vievs(request):
#     username = request.data.get('username')
#     password = request.data.get('password')


#     user = authenticate(request, username=username, password=password)

#     if user is None:
#         return Response({'message': 'Прувет ти гдето ошибся'})

#     login(request, user)
#     return Response({'message': 'Поздровляю ты вошол в свой акаунт'})






# @api_view(['POST'])
# def user_logout(request):
#     logout(request)
#     return Response({'message': 'Ты вышел'})


# REST_FRAMEWORK = {
#     'DEFAULT_AUTHENTICATION_CLASSES':[
#         'rest_framework_simplejwt.authentication.JWTAuthentication',
#         'rest_framework.authentication.SessionAuthentication',
#     ],
#     'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.LimitOffsetPagination',
#     'PAGE_SIZE': 5,
#     "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
# }
# from datetime import timedelta


# SIMPLE_JWT = {
#     "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
#     "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
#     "AUTH_HEADER_TYPES": ("Bearer",),
# }


# from django.contrib import admin
# from django.urls import path, include
# from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path("schema/", SpectacularAPIView.as_view(), name="schema"),
#     path("swagger/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger"),
#     path('acount/', include('acount.urls')),
#     path('' ,include('resturan.urls'))
# ]


