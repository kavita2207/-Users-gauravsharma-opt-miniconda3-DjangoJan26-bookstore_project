from django.urls import path
from . import views

urlpatterns = [
    path("", views.intro, name="intro"),
    path("home/", views.home, name="home"),
    path("books/", views.books, name="books"),
    path("about/", views.about, name="about"),
]

