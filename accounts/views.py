from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.http import HttpResponse
from django.conf import settings
from .forms import RegisterForm, LoginForm, ForgotPasswordForm, ResetPasswordForm, OTPVerificationForm
from .models import PasswordResetOTP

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

def forgot_password_view(request):
	if request.method == 'POST':
		form = ForgotPasswordForm(request.POST)
		if form.is_valid():
			email = form.cleaned_data['email']
			try:
				user = User.objects.get(email=email)
				
				# Generate OTP
				otp_instance = PasswordResetOTP.generate_otp(user)
				
				# Create OTP email
				subject = 'Password Reset OTP'
				message = render_to_string('accounts/otp_email.html', {
					'user': user,
					'otp': otp_instance.otp,
				})
				
				# Send email (in production, configure email backend)
				try:
					send_mail(
						subject,
						f'Your password reset OTP is: {otp_instance.otp}',
						settings.DEFAULT_FROM_EMAIL,
						[email],
						fail_silently=False,
						html_message=message
					)
					messages.success(request, 'OTP has been sent to your email address.')
				except Exception as e:
					# For development, show the OTP in messages instead of email
					messages.info(request, f'Email not configured. Your OTP is: {otp_instance.otp}')
				
				# Store email in session for OTP verification
				request.session['reset_email'] = email
				return redirect('verify_otp')
					
			except User.DoesNotExist:
				# Don't reveal whether email exists or not for security
				messages.success(request, 'If an account with this email exists, an OTP has been sent.')
			
			return redirect('forgot_password')
		else:
			messages.error(request, 'Please enter a valid email address.')
	else:
		form = ForgotPasswordForm()
	
	return render(request, 'accounts/forgot_password.html', {'form': form})

def verify_otp_view(request):
	if 'reset_email' not in request.session:
		messages.error(request, 'Please request a password reset first.')
		return redirect('forgot_password')
	
	if request.method == 'POST':
		form = OTPVerificationForm(request.POST)
		if form.is_valid():
			otp_code = form.cleaned_data['otp']
			email = request.session['reset_email']
			
			try:
				user = User.objects.get(email=email)
				otp_instance = PasswordResetOTP.objects.filter(
					user=user, 
					otp=otp_code, 
					is_used=False
				).first()
				
				if otp_instance and otp_instance.is_valid():
					# Mark OTP as used
					otp_instance.is_used = True
					otp_instance.save()
					
					# Store user ID in session for password reset
					request.session['reset_user_id'] = user.id
					del request.session['reset_email']  # Clear email from session
					
					messages.success(request, 'OTP verified successfully. Please set your new password.')
					return redirect('reset_password_otp')
				else:
					messages.error(request, 'Invalid or expired OTP. Please try again.')
			except User.DoesNotExist:
				messages.error(request, 'Invalid OTP. Please try again.')
		else:
			messages.error(request, 'Please enter a valid 6-digit OTP.')
	else:
		form = OTPVerificationForm()
	
	return render(request, 'accounts/verify_otp.html', {'form': form})

def reset_password_otp_view(request):
	if 'reset_user_id' not in request.session:
		messages.error(request, 'Please verify your OTP first.')
		return redirect('forgot_password')
	
	try:
		user = User.objects.get(id=request.session['reset_user_id'])
	except User.DoesNotExist:
		messages.error(request, 'Invalid session. Please try again.')
		return redirect('forgot_password')
	
	if request.method == 'POST':
		form = ResetPasswordForm(request.POST)
		if form.is_valid():
			new_password = form.cleaned_data['password']
			user.set_password(new_password)
			user.save()
			
			# Clear session
			del request.session['reset_user_id']
			
			messages.success(request, 'Your password has been reset successfully. You can now log in with your new password.')
			return redirect('login')
		else:
			messages.error(request, 'Please correct the errors below.')
	else:
		form = ResetPasswordForm()
	
	return render(request, 'accounts/reset_password_otp.html', {'form': form, 'user': user})

def reset_password_view(request, uidb64, token):
	try:
		uid = force_str(urlsafe_base64_decode(uidb64))
		user = User.objects.get(pk=uid)
	except (TypeError, ValueError, OverflowError, User.DoesNotExist):
		user = None

	if user is not None and default_token_generator.check_token(user, token):
		if request.method == 'POST':
			form = ResetPasswordForm(request.POST)
			if form.is_valid():
				new_password = form.cleaned_data['password']
				user.set_password(new_password)
				user.save()
				messages.success(request, 'Your password has been reset successfully. You can now log in with your new password.')
				return redirect('login')
			else:
				messages.error(request, 'Please correct the errors below.')
		else:
			form = ResetPasswordForm()
		
		return render(request, 'accounts/reset_password.html', {'form': form, 'user': user})
	else:
		messages.error(request, 'The password reset link is invalid or has expired.')
		return redirect('forgot_password')

# Create your views here.
