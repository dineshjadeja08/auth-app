from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
import re

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, min_length=6)
    confirm_password = forms.CharField(widget=forms.PasswordInput, min_length=6)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if not re.match(r'^[A-Za-z]+$', password):
            raise ValidationError('Password must contain only letters (A–Z, a–z).')
        if len(password) < 6:
            raise ValidationError('Password must be at least 6 characters.')
        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned_data

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if not re.match(r'^[A-Za-z]+$', password):
            raise ValidationError('Password must contain only letters (A–Z, a–z).')
        if len(password) < 6:
            raise ValidationError('Password must be at least 6 characters.')
        return password

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        max_length=254,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address',
            'required': True
        })
    )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise ValidationError('Email is required.')
        return email.lower()

class OTPVerificationForm(forms.Form):
    otp = forms.CharField(
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter 6-digit OTP',
            'required': True,
            'pattern': '[0-9]{6}',
            'title': 'Please enter a 6-digit OTP'
        }),
        label='Enter OTP'
    )

    def clean_otp(self):
        otp = self.cleaned_data.get('otp')
        if not otp or not otp.isdigit() or len(otp) != 6:
            raise ValidationError('Please enter a valid 6-digit OTP.')
        return otp

class ResetPasswordForm(forms.Form):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter new password',
            'required': True
        }),
        min_length=6,
        label='New Password'
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm new password',
            'required': True
        }),
        min_length=6,
        label='Confirm New Password'
    )

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if not re.match(r'^[A-Za-z]+$', password):
            raise ValidationError('Password must contain only letters (A–Z, a–z).')
        if len(password) < 6:
            raise ValidationError('Password must be at least 6 characters.')
        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned_data
