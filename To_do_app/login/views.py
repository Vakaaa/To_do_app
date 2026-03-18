from django.shortcuts import render,redirect
from django.contrib.auth import login,logout
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm

def logout1(request):
    logout(request)
    return redirect('main')

def login1(request):
    if request.method == "POST":
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect("main")
    else:
        form = AuthenticationForm()
    context = {
        "form":form
    }
    return render(request,'login/login.html',context=context)

def register(request):
    
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect("main")
    else:
        form = UserCreationForm()
    context = {
        "form":form
    }
    
    return render(request,'login/register.html',context=context)

