from django.shortcuts import render
from django.urls import path
from .views import RegisterUser, register_page
from . import views
from .views import login_page, register_page
from django.urls import path
from .views import RegisterUser, register_page
def register_success(request):
    return render(request, "users/register_success.html")

from django.urls import path
from .views import register_page, login_page

urlpatterns = [
    path('register/', RegisterUser.as_view()),
    path('register/', views.register, name='register'),
    # path('register/', RegisterUser.as_view(), name='register_api'),
    # path('register-page/', register_page, name='register_page'),
    # path('login/', LoginUser.as_view(), name='login_api'),
    path('login-page/', login_page, name='login_page'),
    path("register-success/", register_success, name="register_success"),
    path("register-page/", register_page, name="register_page"),
    path("login/", login_page, name="login"),

]