from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import RainbowUserCreationForm, RainbowAuthenticationForm

def signup_view(request):
    if request.method == 'POST':
        form = RainbowUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RainbowUserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = RainbowAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = RainbowAuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})
