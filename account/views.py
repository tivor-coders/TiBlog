from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login , logout
from django.contrib import messages
from .forms import LoginForm , RegisterForm , EditForm


# Create your views here.

def user_register(request):
    if request.user.is_authenticated == True:
        return redirect('/')
    #-------
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
           username = form.cleaned_data.get('username')
           email = form.cleaned_data.get('email')
           password = form.cleaned_data.get('password1')
           user = User.objects.create_user(username=username , email=email , password=password)
           user.save()
        
        return redirect('/')
    else:
        form = RegisterForm()


    return render(request , 'account/register.html' , {'form':form})


def  user_login(request):
    if request.user.is_authenticated == True:
        return redirect('/')
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = User.objects.get(username=form.cleaned_data.get('username'))
            login(request , user)
            return redirect('home_app:home')
    else:
        form = LoginForm



    return render(request, 'account/login.html', {'form':form})




def user_edit(request):
    user = request.user
    form = EditForm(instance=user)
    if request.method == 'POST':
        form = EditForm(instance=user , data=request.POST)
        if form.is_valid():
            form.save()

    return render(request , 'account/user_edit.html',{'form':form})

def user_logout(request):
    logout(request)
    return redirect('/')
