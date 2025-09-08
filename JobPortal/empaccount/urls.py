from empaccount.views import empaccount, emplogin, jobportal
from django.urls import path

urlpatterns = [
    path("empaccount/", empaccount, name= "empaccount"),
    path("emplogin/", emplogin, name="emplogin"),
    path("jobportal/", jobportal, name="jobportal")
]