
from django import forms
from django.contrib.auth.models import User
from .models import CustomerProfile


# User Profile Form
class UserProfileForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['first_name', 'last_name']

        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter First Name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Last Name'
            }),
        }


# Customer Profile Form
class CustomerProfileForm(forms.ModelForm):

    class Meta:
        model = CustomerProfile
        fields = ['phone', 'profile_photo']

        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Phone Number'
            }),
        }
