from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from account.managers import CustomUserManager


# Create your models here.


class User(AbstractBaseUser,PermissionsMixin):
    email = models.EmailField(unique = True)
    mobile = models.CharField(max_length=15, blank = True, null = True)
    fullname = models.CharField(max_length=80, blank = True, null = True)

    gender = models.CharField(max_length=10, blank = True, null = True)
    qualification = models.CharField(max_length=100, blank = True, null = True)
    degree = models.CharField(max_length=100, blank = True, null = True)
    majored_in = models.CharField(max_length=100, blank = True, null = True)
    cgpa = models.DecimalField(max_digits=4, decimal_places=2, blank = True, null = True)
    college_Name = models.CharField(max_length=200, blank = True, null = True)
    job_Title = models.CharField(max_length=100, blank = True, null = True)
    experience = models.CharField(max_length=50, blank = True, null = True)
    salary = models.CharField(max_length=50, blank = True, null = True)
    job_type = models.CharField(max_length=100, blank = True, null = True)
    work_Schedule = models.CharField(max_length=100, blank = True, null = True)
    work_Setting = models.CharField(max_length=100, blank = True, null = True)
    description = models.TextField(blank = True, null = True)
    document = models.FileField(upload_to="documents/", blank = True, null = True)
    

    is_active = models.BooleanField(default = True)
    is_staff = models.BooleanField(default = False)
    date_joined = models.DateTimeField(auto_now_add = True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email

