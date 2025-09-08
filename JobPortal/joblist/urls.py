from django.urls import path
from .views import jobdetail, job_ud, bulk_create_job, job_list
from . import views

urlpatterns =[
    path("job",jobdetail),
    path("job_ud/<int:id>", job_ud),
    path("bulk_create", bulk_create_job),
    path("add_job/", views.add_job, name="add_job"),
    path("my_jobs/", views.my_jobs, name="my_jobs"),
    path('jobs/', views.job_list, name="job_list"),
    path("apply_job/<int:job_id>", views.apply_job, name="apply_job"),
    path("applications/", views.my_applications, name="my_applications"),
]