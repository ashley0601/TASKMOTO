from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.hashers import make_password
from .models import EventRegistration


class EventRegistrationForm(forms.ModelForm):
    class Meta:
        model = EventRegistration
        fields = ['full_name', 'email', 'age', 'password']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter your Gmail address'
            }),
            'age': forms.NumberInput(attrs={
                'placeholder': 'Enter your age'
            }),
            'password': forms.PasswordInput(attrs={
                'placeholder': 'Create a secure password'
            }),
        }

    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name')
        if len(full_name) < 5:
            raise ValidationError("Full name must be at least 5 characters.")
        return full_name

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email.endswith('@gmail.com'):
            raise ValidationError("Email must end with @gmail.com.")
        return email

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 18:
            raise ValidationError("Age must be 18 and above.")
        return age

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters.")
        return password

    def save(self, commit=True):
        registration = super().save(commit=False)
        registration.password = make_password(self.cleaned_data['password'])
        if commit:
            registration.save()
        return registration