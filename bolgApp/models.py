from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class Login(AbstractUser):
    is_user = models.BooleanField(default=False)
    email=models.EmailField(unique=True)


class UserRegistration(models.Model):
    user=models.OneToOneField(Login,on_delete=models.CASCADE,related_name='user')
    name=models.CharField(max_length=200)
    contact=models.IntegerField()
    profile=models.ImageField(upload_to='uploads/')


class Blog(models.Model):
    user=models.ForeignKey(Login,on_delete=models.CASCADE,related_name='blog')
    blog_title=models.CharField(max_length=300)
    content=models.TextField()
    image=models.ImageField(upload_to='uploads/')
    date=models.DateField()


