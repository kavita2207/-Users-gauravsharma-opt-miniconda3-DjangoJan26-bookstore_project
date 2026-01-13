from django.shortcuts import render

def home(request):
    return render(request, "basic_app/home.html")

def books(request):
    return render(request, "basic_app/books.html")

def about(request):
    return render(request, "basic_app/about.html")

def intro(request):
    return render(request, "basic_app/intro.html")

from django.shortcuts import render

# Create your views here.
