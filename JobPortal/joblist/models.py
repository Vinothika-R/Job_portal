from django.db import models
from django.conf import settings
from empaccount.models import EmpUser 

# Create your models here.

class Job(models.Model):
    JOB_TYPE = [('FT','FullTime'), ('PT','PartTime'),('CN','Contract'),('IN','Intern')]
    WORK_MODE = [('WFH','Work from Home'),('WFO','Work from Office'),('Hybrid','Hybrid')]

   
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    job_type = models.CharField(max_length=50, choices = JOB_TYPE)
    work_mode = models.CharField(max_length=50, choices = WORK_MODE, default = 'WFO')
    description = models.TextField()
    requirements = models.TextField(blank=True)
    salary = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    posted_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField(null = True, blank = True)
    is_active = models.BooleanField(default=True)
    posted_by = models.ForeignKey(EmpUser, on_delete=models.CASCADE, null=True, blank=True, related_name='jobs')
   
    def __str__(self):
        return f"{self.title} at {self.company}"


class JobApplication(models.Model):
    STATUS_TYPE=[('pending','Pending'),('reviewed','Reviewed'),('shorlisted','Shorlisted'),('rejected','Rejected'),('hired','Hired')]

    job = models.ForeignKey('Job', on_delete=models.CASCADE, related_name='applications')
    applicant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    cover_letter = models.TextField(blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    applied_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_TYPE, default='pending')

    def __str__(self):
        return f"{self.applicant} applied for {self.job}"

