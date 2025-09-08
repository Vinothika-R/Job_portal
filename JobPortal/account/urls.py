from account.views import home_page, account_creation, registered, login, jobportal
from django.urls import path

urlpatterns = [
    path("", home_page, name = "home"),
    path("createaccount/",account_creation,name = "createaccount"),
    path("registered/", registered, name="registered"),
    path("login/", login, name="login"),
    path("jobportal/", jobportal, name="jobportal")
]