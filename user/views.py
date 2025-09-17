from django.shortcuts import render, redirect
from .models import CustomUser as user

# Create your views here.

def list_users(request):
    users = user.objects.all()
    return render(request, 'list_users.html', {'users': users}) # Recorrer lista

def create_user(request):
    users = user(username=request.POST['username'],
                 email=request.POST['email'],
                 first_name=request.POST['first_name'],
                 last_name=request.POST['last_name'],
                 )
    users.save()
    return redirect('/users/')

def delete_user(request, user_id):
    users = user.objects.get(id=user_id)
    users.delete()
    return redirect('/users/')