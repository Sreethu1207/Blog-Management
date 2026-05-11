from django import forms
from django.contrib.auth.forms import UserCreationForm

from bolgApp.models import Login, UserRegistration, Blog


class DateInput(forms.DateInput):
    input_type = 'date'


class LoginForm(UserCreationForm):
    username = forms.CharField()
    email = forms.EmailField()
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm password', widget=forms.PasswordInput)

    class Meta:
        model = Login
        fields =('username', 'email', 'password1', 'password2',)


class UserForm(forms.ModelForm):
    class Meta:
        model = UserRegistration
        fields = ('name', 'contact', 'profile',)


class BlogForm(forms.ModelForm):
    date = forms.DateField(widget=DateInput)

    class Meta:
        model =Blog
        fields =('blog_title','content','image','date',)
