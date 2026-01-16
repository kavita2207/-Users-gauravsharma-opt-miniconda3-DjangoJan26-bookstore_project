from django.shortcuts import render
from .models import BlogPost   
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect
from django.contrib.auth.models import User


def home(request):
    return render(request, "basic_app/home.html")

@login_required
def books(request):
    return render(request, "basic_app/books.html")


def about(request):
    return render(request, "basic_app/about.html")

def intro(request):
    return render(request, "basic_app/intro.html")

def blog_list(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, "basic_app/blog_list.html", {"posts": posts})

def blog_detail(request, post_id):
    post = BlogPost.objects.get(id=post_id)
    comments = post.comments.all()
    return render(request, "basic_app/blog_detail.html", {"post": post, "comments": comments})

@login_required
def user_profile(request):
    user = request.user
    posts = BlogPost.objects.filter(author=user)
    return render(request, "basic_app/profile.html", {"user": user, "posts": posts})

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect("/home/")
        else:
            return render(request, "basic_app/login.html", {"error": "Invalid credentials"})

    return render(request, "basic_app/login.html")

def user_register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Check if passwords match
        if password != confirm_password:
            return render(request, "basic_app/register.html", {"error": "Passwords do not match"})

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, "basic_app/register.html", {"error": "Username already exists"})

        # Check if email already exists
        if User.objects.filter(email=email).exists():
            return render(request, "basic_app/register.html", {"error": "Email already exists"})

        # Create new user
        user = User.objects.create_user(username=username, email=email, password=password, first_name=name)
        user.save()

        # Login user automatically after registration
        login(request, user)
        return redirect("/")

    return render(request, "basic_app/register.html")
