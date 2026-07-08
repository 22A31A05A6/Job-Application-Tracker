from django import forms
from .models import Company, JobApplication, InterviewRound


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['name', 'website', 'location', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = [
            'company', 'role_title', 'status', 'application_date', 'deadline',
            'next_interview_date', 'job_posting_url', 'salary_range',
            'location', 'remote', 'notes',
        ]
        widgets = {
            'application_date': forms.DateInput(attrs={'type': 'date'}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'next_interview_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'rows': 4}),
        }


class InterviewRoundForm(forms.ModelForm):
    class Meta:
        model = InterviewRound
        fields = ['round_type', 'scheduled_at', 'interviewer', 'feedback', 'completed']
        widgets = {
            'scheduled_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'feedback': forms.Textarea(attrs={'rows': 3}),
        }
