from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Job, JobApplication
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response

@csrf_exempt
def jobdetail(request):
    if request.method == "POST":
        payload = json.loads(request.body)

        instance = Job.objects.create(
            title = payload.get("title"),
            company = payload.get("company"),
            location = payload.get("location"),
            job_type = payload.get("job_type"),
            work_mode = payload.get("work_mode"),
            description = payload.get("description"),
            requirements = payload.get("requirements"),
            salary = payload.get("salary"),
            posted_at = payload.get("posted_at"),
            deadline = payload.get("deadline"),
            is_active = payload.get("is_active"),
        )

        return JsonResponse({"message":"record created", "details":{"id": instance.id, "title": instance.title, "company":instance.company}})

    elif request.method == "GET":
        records = Job.objects.all()
        jobs_list = []
        for record in records:
            jobs_list.append(
                {
                "title": record.title,
                "company": record.company,
                "location" : record.location,
                "job_type" : record.job_type,
                "work_mode" : record.work_mode,
                "description" : record.description,
                "requirements" : record.requirements,
                "salary" : record.salary,
                "posted_at" : record.posted_at,
                "deadline" : record.deadline,
                "is_active" : record.is_active,   
                }
            )
        return JsonResponse(jobs_list, safe = False)

@csrf_exempt
def job_ud(request, id):
    if request.method == "PUT":
        payload = json.loads(request.body)

        instance = Job.objects.get(id=id)

        instance.title = payload.get("title", instance.title)
        instance.company = payload.get("company", instance.company)
        instance.location = payload.get("location", instance.location)
        instance.job_type = payload.get("job_type", instance.job_type)
        instance.work_mode = payload.get("work_mode", instance.work_mode)
        instance.description = payload.get("description", instance.description)
        instance.requirements = payload.get("requirements", instance.requirements)
        instance.salary = payload.get("salary", instance.salary)
        instance.posted_at = payload.get("posted_at", instance.posted_at)
        instance.deadline = payload.get("deadline", instance.deadline)
        instance.is_active = payload.get("is_active", instance.is_active)

        instance.save()

        return JsonResponse({"message":"record updated", "details":{"id": instance.id, "title": instance.title, "company":instance.company}})

    elif request.method == "DELETE":
        instance = Job.objects.get(id=id)
        instance.delete()
        return JsonResponse({"message":"record deleted", "details":{"id": instance.id, "title": instance.title, "company":instance.company}})

@api_view(["GET","POST"])
def bulk_create_job(request):
    if request.method == "POST":
        data = request.data

        Jobs = [
            Job(
                title = payload.get("title"),
                company = payload.get("company"),
                location = payload.get("location"),
                job_type = payload.get("job_type"),
                work_mode = payload.get("work_mode"),
                description = payload.get("description"),
                requirements = payload.get("requirements"),
                salary = payload.get("salary"),
                posted_at = payload.get("posted_at"),
                deadline = payload.get("deadline"),
                is_active = payload.get("is_active"),
            ) for payload in data
        ]
        Job.objects.bulk_create(Jobs)
        return Response("Bulk creation of Jobs Successful")
    else:
        return Response("pass massive data to complete and store in DB")

def add_job(request):
    if request.method == "POST":

        employer = request.user
        
        job = Job.objects.create(
            title = request.POST.get("title"),
            company = request.POST.get("company"),
            location = request.POST.get("location"),
            job_type = request.POST.get("job_type"),
            work_mode = request.POST.get("work_mode"),
            description = request.POST.get("description"),
            requirements = request.POST.get("requirements"),
            salary = request.POST.get("salary"),
            posted_by = employer
        )
        

        return redirect("my_jobs")
        # print("User:", request.user, " Authenticated:", request.user.is_authenticated)
    return render(request,"add_job.html")

def my_jobs(request):
    employer = request.user 
    jobs = Job.objects.filter(posted_by=employer)
    return render(request, "my_jobs.html", {"jobs": jobs})

def job_list(request):

    title_filter = request.GET.get("title")
    company_filter = request.GET.get("company")
    job_type_filter = request.GET.get("job_type")
    location_filter = request.GET.get("location")

    jobs = Job.objects.all()
    if title_filter:
        jobs = jobs.filter(title=title_filter)
    if company_filter:
        jobs = jobs.filter(company=company_filter)
    if job_type_filter:
        jobs = jobs.filter(job_type=job_type_filter)
    if location_filter:
        jobs = jobs.filter(location=location_filter)

    companies = Job.objects.values_list('company', flat=True).distinct()
    locations = Job.objects.values_list('location', flat=True).distinct()
    titles = Job.objects.values_list('title', flat=True).distinct()

    context = {
        "jobs": jobs,
        "companies": companies,
        "locations": locations,
        "titles": titles,   
        "user": request.user, 
    }

    return render(request, "jobportal.html", context)


def apply_job(request, job_id):

    job = get_object_or_404(Job, id = job_id)

    if request.method == "POST":
        cover_letter = request.POST.get("cover_letter", "")
        resume = request.FILES.get("resume",None)
        JobApplication.objects.create(

            job = job,
            applicant = request.user,
            cover_letter = cover_letter,
            resume = resume,
        )
        return redirect('my_applications')
    return render(request,"apply_job.html",{"job":job})

def my_applications(request):
    applications = JobApplication.objects.filter(applicant=request.user)
    return render(request, "my_applications.html", {"applications": applications})
