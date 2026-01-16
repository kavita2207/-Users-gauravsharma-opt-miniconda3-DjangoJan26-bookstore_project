from django.urls import path
from . import views

urlpatterns = [
    path("", views.user_login, name="login"),
    path("register/", views.user_register, name="register"),
    path("home/", views.home, name="home"),
    path("books/", views.books, name="books"),
    path("about/", views.about, name="about"),
    path("blog/", views.blog_list, name="blog_list"),
    path("blog/<int:post_id>/", views.blog_detail, name="blog_detail"),
    path("profile/", views.user_profile, name="user_profile"),
]

