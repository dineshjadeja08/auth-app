from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import RegisterForm, LoginForm

def register_view(request):
	if request.method == 'POST':
		form = RegisterForm(request.POST)
		if form.is_valid():
			user = User.objects.create_user(
				username=form.cleaned_data['username'],
				email=form.cleaned_data['email'],
				password=form.cleaned_data['password']
			)
    			messages.success(request, 'Registration successful! Please log in.')
			return redirect('login')
		else:
			messages.error(request, 'Please correct the errors below.')
	else:
		form = RegisterForm()
	return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
	if request.method == 'POST':
		form = LoginForm(request.POST)
		if form.is_valid():
			username = form.cleaned_data['username']
			password = form.cleaned_data['password']
			user = authenticate(request, username=username, password=password)
			if user is not None:
				login(request, user)
				return redirect('home')
			else:
				messages.error(request, 'Invalid username or password.')
		else:
			messages.error(request, 'Please correct the errors below.')
	else:
		form = LoginForm()
	return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
	logout(request)
	messages.success(request, 'You have been logged out.')
	return redirect('login')

@login_required
def home_view(request):
	return render(request, 'accounts/home.html')

# Create your views here.
