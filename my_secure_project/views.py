from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


# Home page (public)
def home(request):
    return render(request, "home.html")


# Secure page (only accessible by logged-in users)
@login_required
def secure(request):
    return render(request, "secure.html")


# Registration page
def register(request):
    form = UserCreationForm()
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")  # Redirect to login after registration
    return render(request, "register.html", {"form": form})


# Login page
def login(request):
    next_url = request.GET.get(
        "next", "home"
    )  # Default to 'home' if no 'next' parameter
    form = AuthenticationForm()
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect(next_url)  # Redirect to 'next' URL or home
    return render(request, "login.html", {"form": form})


# Logout page
def logout_request(request):
    logout(request)
    return redirect("login")  # Redirect to login page after logout
