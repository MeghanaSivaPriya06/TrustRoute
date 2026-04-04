from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import get_user_model
from rest_framework import generics
from .serializers import RegisterSerializer
from .forms import RegisterForm, WorkerProfileForm

User = get_user_model()


# ---------- API REGISTER VIEW ----------
class RegisterUser(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer


# ---------- HTML REGISTER PAGE ----------
def register_page(request):
    if request.method == "POST":
        serializer = RegisterSerializer(data=request.POST)

        if serializer.is_valid():
            serializer.save()
            messages.success(request, "You have registered successfully!")
            return redirect("register_success")

        return render(request, "users/register.html", {"errors": serializer.errors})

    return render(request, "users/register.html")


# ---------- HTML LOGIN PAGE ----------
def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("home")

        messages.error(request, "Invalid username or password")

    # IMPORTANT — this must be users/login.html
    return render(request, "users/login.html")


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Registration successful!")
        return redirect("login")

    return render(request, "register.html")