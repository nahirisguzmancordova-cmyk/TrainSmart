from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify


# Modelo personalizado de usuario
class User(AbstractUser):
    full_name = models.CharField(max_length=255)

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    photo = models.ImageField(default='Profile/default-user.png',upload_to='profiles/', blank=True, null=True)
    profession = models.CharField(max_length=100, blank=True, null=True)
    about = models.TextField(blank=True, null=True)
    birthday = models.DateField(blank=True, null=True)
    twitter = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)



    def __str__(self):
          return self.user.username
