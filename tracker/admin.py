from django.contrib import admin
from .models import Company, JobApplication, InterviewRound


class InterviewRoundInline(admin.TabularInline):
    model = InterviewRound
    extra = 1


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'website')
    search_fields = ('name', 'location')


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('role_title', 'company', 'status', 'application_date', 'deadline', 'updated_at')
    list_filter = ('status', 'remote')
    search_fields = ('role_title', 'company__name')
    inlines = [InterviewRoundInline]


@admin.register(InterviewRound)
class InterviewRoundAdmin(admin.ModelAdmin):
    list_display = ('application', 'round_type', 'scheduled_at', 'completed')
    list_filter = ('round_type', 'completed')
