from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout


@api_view(['POST'])
def register_api_view(request):
    username = request.data.get('username')
    password1 = request.data.get('password1')
    password2 = request.data.get('password2')
    
    if not username or not password1:
        return Response({'error':'вы не написали username или password'})
    if password1 != password2:
        return Response({'error':'у вас неправильно не совподает пороль подверждения'})
    user = User.object.filter(request, username=username)
    
    if not user:
        return Response({'error':'user не найден'})
    
    user = User.objects.create_user(request, username=username, password=password1)
    return Response({'создан':'успешно user создан'})


@api_view(['POST'])
def login_api_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response({'error':'вы не написали username или password'})
    if not User.objects.filter(username=username).exists():
        return Response({'error':'user не найден'})
    user = authenticate(request, username=username, password=password)
    
    if user is None:
        return Response({'error':'неправильный username или password'})
    login(request, user)
    return Response({'успешно':'вы успешно вошли в аккаунт'})


@api_view(['GET','POST'])
def logout_api_view(request):
    logout(request)
    return Response({'успешно':'вы успешно вышли из аккаунта'})