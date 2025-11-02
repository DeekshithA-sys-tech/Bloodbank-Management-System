from django import forms
from django.contrib.auth.models import User
from . import models


class DonorUserForm(forms.ModelForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email (@gmail.com)'})
    )
    
    class Meta:
        model=User
        fields=['first_name','last_name','username','email','password']
        widgets = {
            'first_name': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter First Name'}),
            'last_name': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter Last Name'}),
            'username': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter Username'}),
            'password': forms.PasswordInput(attrs={'required': True, 'placeholder': 'Enter Password'})
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email.endswith('@gmail.com'):
            raise forms.ValidationError('Email must be a Gmail address (@gmail.com)')
        return email

class DonorForm(forms.ModelForm):
    mobile = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter 10-digit mobile number',
            'pattern': '[0-9]*',
            'title': 'Please enter only digits',
            'maxlength': '10',
            'minlength': '10'
        })
    )
    
    class Meta:
        model=models.Donor
        fields=['bloodgroup','address','mobile','profile_pic']
        widgets = {
            'bloodgroup': forms.Select(attrs={'required': True}),
            'address': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter Address'}),
            'profile_pic': forms.FileInput(attrs={'placeholder': 'Upload Profile Picture (Optional)'})
        }
    
    def clean_mobile(self):
        mobile = self.cleaned_data.get('mobile')
        if not mobile.isdigit():
            raise forms.ValidationError('Mobile number must contain only digits')
        if len(mobile) != 10:
            raise forms.ValidationError('Mobile number must be exactly 10 digits')
        return mobile

class DonationForm(forms.ModelForm):
    age = forms.IntegerField(
        required=True,
        min_value=18,
        max_value=65,
        widget=forms.NumberInput(attrs={'placeholder': 'Enter Age (18-65)'})
    )
    
    class Meta:
        model=models.BloodDonate
        fields=['age','bloodgroup','disease','unit']
        widgets = {
            'bloodgroup': forms.Select(attrs={'required': True}, choices=[
                ('', 'Select Blood Group'),
                ('A+', 'A+'),
                ('A-', 'A-'),
                ('B+', 'B+'),
                ('B-', 'B-'),
                ('AB+', 'AB+'),
                ('AB-', 'AB-'),
                ('O+', 'O+'),
                ('O-', 'O-'),
            ]),
            'disease': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter Disease (if any) or None'}),
            'unit': forms.NumberInput(attrs={'required': True, 'placeholder': 'Enter Units of Blood'})
        }
