from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout, get_user_model
from account.models import User
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages

# Create your views here.
from django.contrib import messages

User = get_user_model()

def home_page(request):
    return render(request, "index.html")

def account_creation(request):  
    if request.method == "POST":
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        fullname = request.POST.get("fullname")     
        password = request.POST.get("password")

        if not all([email, mobile, fullname, password]):
            messages.error(request, "Please fill all fields.")
            return render(request, "createaccount.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "This user already exists.")

        user = User.objects.create_user(
            email=email,
            mobile=mobile,
            # password=password,
            fullname=fullname,
        )

        user.set_password(password)
        user.save()

        request.session["new_user_id"] = user.id

        # messages.success(request, "Account created successfully.")
        return redirect("registered")

    return render(request, "createaccount.html")

def registered(request):
    user_id = request.session.get("new_user_id")
    if not user_id:
        return redirect("createaccount")

    user = User.objects.get(id=user_id)

    if request.method == "POST":
        user.gender = request.POST.get("Gender")
        user.qualification = request.POST.get("qualification")
        user.degree = request.POST.get("Degree")
        user.majored_in = request.POST.get("Majored in")
        user.cgpa = request.POST.get("CGPA")
        user.college_Name = request.POST.get("College Name")
        user.job_Title = request.POST.get("Job Title")
        user.experience = request.POST.get("experience")
        user.salary = request.POST.get("Salary")
        user.job_type = request.POST.get("job type")
        user.work_Schedule = request.POST.get("Work Schedule")
        user.work_Setting= request.POST.get("Work Setting")
        user.description = request.POST.get("Description")
        if request.FILES.get("document"):
            user.document = request.FILES("document")
        
        user.save()

        del request.session["new_user_id"]
        messages.success(request, "Details saved successfully.")
        
        return redirect("login")

    return render(request, "registered.html", {"user": user})
@csrf_exempt
def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, email=email, password=password)

        if user is not None:
            auth_login(request, user)  
            return redirect("job_list")  
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

def jobportal(request):
    return render(request, "jobportal.html")

