from django import forms
from django.contrib.auth.models import User
from . import models


class PatientUserForm(forms.ModelForm):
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

class PatientForm(forms.ModelForm):
    age = forms.IntegerField(
        required=True,
        min_value=1,
        max_value=150,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Enter Age',
            'min': '1',
            'max': '150',
            'title': 'Please enter age between 1 and 150'
        })
    )
    mobile = forms.CharField(
        required=True,
        min_length=10,
        max_length=10,
        widget=forms.TextInput(attrs={'placeholder': 'Enter 10-digit Mobile Number'})
    )
    
    class Meta:
        model=models.Patient
        fields=['age','bloodgroup','disease','address','doctorname','mobile','profile_pic']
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
            'disease': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter Disease'}),
            'address': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter Address'}),
            'doctorname': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter Doctor Name'}),
            'profile_pic': forms.FileInput(attrs={'placeholder': 'Upload Profile Picture (Optional)'})
        }
    
    def clean_mobile(self):
        mobile = self.cleaned_data.get('mobile')
        if not mobile.isdigit():
            raise forms.ValidationError('Mobile number must contain only digits')
        if len(mobile) != 10:
            raise forms.ValidationError('Mobile number must be exactly 10 digits')
        return mobile
