from django.forms import ModelForm
from django import forms
from .models import CustomUser
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import ReadOnlyPasswordHashField

#====================================================================================================================================

class CustomUserCreationForm (forms.ModelForm):
    password1=forms.CharField(label='password',widget=forms.PasswordInput)
    password2=forms.CharField(label='Repassword',widget=forms.PasswordInput)
    class Meta:
        model = CustomUser
        fields = ['mobile_number','email','name','family','gender']
        
    def clean_password2(self):
        pass1=self.cleaned_data['password1']
        pass2=self.cleaned_data['password2']
        if pass1 and pass2 and pass1 != pass2 :
            raise ValidationError('رمز عبور و تکرار آن با هن مغایرت دارند')
        return pass2
        
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1']) 
        if commit:
            user.save()   
        return user

#====================================================================================================================================

class CustomUserChangeForm(forms.ModelForm):
    password =ReadOnlyPasswordHashField()
    class Meta:
        model = CustomUser
        fields = ['mobile_number', 'password', 'email', 'name', 'family', 'gender', 'is_active', 'is_staff']

#====================================================================================================================================

