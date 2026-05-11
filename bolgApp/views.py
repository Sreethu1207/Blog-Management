from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect

from bolgApp.forms import LoginForm, UserForm, BlogForm
from bolgApp.models import Blog


# Create your views here.
def index(request):
    return render(request, 'index.html')


def userRegistration(request):
    login_form = LoginForm()
    user_form = UserForm()
    if request.method == 'POST':
        login_form = LoginForm(request.POST)
        user_form = UserForm(request.POST, request.FILES)
        if login_form.is_valid() and user_form.is_valid():
            user = login_form.save(commit=False)
            user.is_user = True
            user.save()
            c = user_form.save(commit=False)
            c.user = user
            c.save()
            return redirect('login_view')
    return render(request, 'registration.html', {'login_form': login_form, 'user_form': user_form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('uname')
        email = request.POST.get('email')
        password = request.POST.get('pass')
        user = authenticate(username=username, email=email, password=password)
        if user is not None:
            login(request, user)
            if user.is_user:
                return redirect('user_dashboard')
            elif user.is_staff:
                return redirect('admin_dashboard')
        else:
            messages.info(request, 'invalid credentials')
    return render(request, 'login.html')


def userDashboard(request):
    return render(request, 'user/user_dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('index')


def create_blog(request):
    form = BlogForm()
    u = request.user
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = u
            obj.save()
            messages.info(request, 'Blog added successfully')
            return redirect('create_blog')
    return render(request, 'user/create_blog.html', {'form': form})


def view_blog(request):
    data = Blog.objects.all().order_by('date')
    return render(request, 'user/view_blog.html', {'data': data})


def detailed_blog(request,id):
    data = Blog.objects.get(id=id)
    return render(request, 'user/detailed_blog.html', {'data': data})


def user_blogs(request):
    data = Blog.objects.filter(user=request.user)
    return render(request, 'user/user_blogs.html', {'data': data})

def update_blog(request,id):
    data=Blog.objects.get(id=id)
    form=BlogForm(instance=data)
    if request.method=='POST':
        form=BlogForm(request.POST,request.FILES,instance=data)
        if form.is_valid():
            form.save()
            messages.info(request,'updated successfully')
            return redirect('user_blogs')
    return render(request,'user/update_blog.html',{'form':form})

def delete_blog(request,id):
    data=Blog.objects.get(id=id)
    data.delete()
    return redirect('user_blogs')
