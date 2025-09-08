from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from account.managers import CustomUserManager

# Create your models here.

class EmpUser(AbstractBaseUser,PermissionsMixin):
    email = models.EmailField(unique = True)
    fullname = models.CharField(max_length=255)
    mobile = models.CharField(max_length=20 )
    company = models.CharField(max_length=255, blank=True)
    industry = models.CharField(max_length=255, blank=True)
    website = models.URLField(blank=True)

    is_active = models.BooleanField(default = True)
    is_staff = models.BooleanField(default = False)
    date_joined = models.DateTimeField(auto_now_add = True)

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='empuser_set', 
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='empuser_permissions_set',
        blank=True
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email