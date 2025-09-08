from django.contrib import admin
from .models import Job, JobApplication

# Register your models here.


class JobAdmin(admin.ModelAdmin):
    list_display = ("title","company","location","job_type","work_mode","salary","posted_at","deadline","is_active")

    list_display_links = ("title","company","location","posted_at","deadline")

    list_editable = ("salary","salary","is_active","work_mode","job_type")

    list_per_page = 10

    search_fields = ("company","title")

admin.site.register(Job, JobAdmin)