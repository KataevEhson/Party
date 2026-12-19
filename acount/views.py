from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from rest_framework.decorators import api_view
from rest_framework.response import Response








@api_view(['POST'])
def create_user_acount_api_views(request):
    username = request.data.get('username')
    password = request.data.get('password')
    password2 = request.data.get('password2')

    if not username or not password or password != password2:
        return Response({'message': 'Еее у тя ошибка исправ'})
    
    user = User.objects.filter(username=username).exists()

    if user:
        return Response({'message': 'Такое имя уже было'})

    User.objects.create_user(username=username, password=password)

    return Response({'message': 'Аккаунт создан успешно'})







@api_view(['POST'])
def user_login_api_vievs(request):
    username = request.data.get('username')
    password = request.data.get('password')


    user = authenticate(request, username=username, password=password)

    if user is None:
        return Response({'message': 'User error'})

    login(request, user)
    return Response({'message': 'Congurulations ты вошол в акк'})






@api_view(['POST'])
def user_logout(request):
    logout(request)
    return Response({'message': 'пока пока'})

