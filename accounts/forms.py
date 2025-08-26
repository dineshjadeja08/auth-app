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
