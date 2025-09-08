from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout, get_user_model
from empaccount.models import EmpUser
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages

# Create your views here.

def empaccount(request):
    if request.method == "POST":
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        fullname = request.POST.get("fullname") 
        password = request.POST.get("password")
        company = request.POST.get("company")
        industry = request.POST.get("industry") 
        website = request.POST.get("website") 

        if not all([email, mobile, fullname, password, company, industry]):
            messages.error(request, "Please fill all fields.")
            return render(request, "empaccount.html")

        if EmpUser.objects.filter(email=email).exists():
            messages.error(request, "This user already exists.")

        user = EmpUser.objects.create_user(
            fullname=fullname,
            email=email,
            # password=password,
            mobile=mobile,
            company=company,
            industry=industry,
            website=website
        )

        user.set_password(password)
        user.save()

        # messages.success(request, "Account created successfully.")
        return redirect("emplogin")

    return render(request, "empaccount.html")

@csrf_exempt
def emplogin(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, email=email, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("add_job") 
        else:
            messages.error(request, "Invalid credentials")
    
    return render(request, "emplogin.html")

def jobportal(request):
    return render(request, "jobportal.html")
