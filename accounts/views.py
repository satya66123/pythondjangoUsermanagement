from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import User, UserActivity
from .forms import UserForm
from django.http import HttpResponseForbidden

def role_allowed(current, target_roles):
    return current.role in target_roles or current.is_superuser

def login_view(request):
    if request.method=='POST':
        u=request.POST.get('username'); p=request.POST.get('password')
        user=authenticate(request, username=u, password=p)
        if user:
            login(request,user)
            UserActivity.objects.create(user=user, action='login')
            return redirect('home')
        else:
            return render(request,'accounts/login.html', {'error':'invalid'})
    return render(request,'accounts/login.html')

def logout_view(request):
    if request.user.is_authenticated:
        UserActivity.objects.create(user=request.user, action='logout')
        logout(request)
    return redirect('login')

@login_required
def home(request):
    return render(request,'accounts/home.html')

@login_required
def user_list(request):
    u=request.user
    if u.role in ['s-admin','admin','hr']:
        users = User.objects.filter(role='customer')
    elif u.role in ['vc','chairman']:
        users = User.objects.exclude(role='customer')
    else:
        return HttpResponseForbidden('not allowed')
    return render(request,'accounts/user_list.html', {'users':users})

@login_required
def user_add(request):
    u=request.user
    if request.method=='POST':
        form=UserForm(request.POST)
        if form.is_valid():
            obj=form.save(commit=False)
            obj.set_password('Pass@123')
            obj.save()
            return redirect('user_list')
    else:
        form=UserForm()
    return render(request,'accounts/user_form.html', {'form':form})

@login_required
def user_edit(request, pk):
    u=request.user
    obj=get_object_or_404(User, pk=pk)
    if obj==u:
        allowed=True
    elif obj.role=='customer' and u.role in ['s-admin','admin','hr']:
        allowed=True
    elif obj.role!='customer' and u.role in ['vc','chairman']:
        allowed=True
    else:
        allowed=False
    if not allowed:
        return HttpResponseForbidden('not allowed')

    if request.method=='POST':
        form=UserForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('user_list')
    else:
        form=UserForm(instance=obj)
    return render(request,'accounts/user_form.html', {'form':form})

@login_required
def user_delete(request, pk):
    u=request.user
    obj=get_object_or_404(User, pk=pk)
    if obj.role=='customer' and u.role in ['s-admin','admin','hr']:
        obj.delete(); return redirect('user_list')
    if u.role in ['vc','chairman']:
        obj.delete(); return redirect('user_list')
    return HttpResponseForbidden('not allowed')

@login_required
def activities(request):
    if request.user.role!='hr' and not request.user.is_superuser:
        return HttpResponseForbidden('not allowed')
    logs = UserActivity.objects.all().order_by('-timestamp')[:500]
    return render(request,'accounts/activities.html', {'logs':logs})
