from django.db import models
from django.urls import reverse


class Company(models.Model):
    name = models.CharField(max_length=200, unique=True)
    website = models.URLField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Companies'

    def __str__(self):
        return self.name


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('WISHLIST', 'Wishlist'),
        ('APPLIED', 'Applied'),
        ('OA', 'Online Assessment'),
        ('PHONE_SCREEN', 'Phone Screen'),
        ('INTERVIEW', 'Interviewing'),
        ('OFFER', 'Offer'),
        ('REJECTED', 'Rejected'),
        ('WITHDRAWN', 'Withdrawn'),
        ('ACCEPTED', 'Accepted'),
    ]

    STATUS_COLORS = {
        'WISHLIST': '#8b8fa3',
        'APPLIED': '#4f7cff',
        'OA': '#c98a2c',
        'PHONE_SCREEN': '#c98a2c',
        'INTERVIEW': '#c98a2c',
        'OFFER': '#2f9e5c',
        'REJECTED': '#d5493f',
        'WITHDRAWN': '#8b8fa3',
        'ACCEPTED': '#2f9e5c',
    }

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='applications')
    role_title = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='WISHLIST')
    application_date = models.DateField(null=True, blank=True)
    deadline = models.DateField(null=True, blank=True)
    next_interview_date = models.DateTimeField(null=True, blank=True)
    job_posting_url = models.URLField(blank=True)
    salary_range = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=200, blank=True)
    remote = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.role_title} @ {self.company.name}"

    def get_absolute_url(self):
        return reverse('application_detail', kwargs={'pk': self.pk})

    @property
    def status_color(self):
        return self.STATUS_COLORS.get(self.status, '#8b8fa3')


class InterviewRound(models.Model):
    ROUND_TYPE_CHOICES = [
        ('PHONE', 'Phone Screen'),
        ('TECHNICAL', 'Technical'),
        ('BEHAVIORAL', 'Behavioral'),
        ('ONSITE', 'Onsite'),
        ('FINAL', 'Final Round'),
        ('OTHER', 'Other'),
    ]

    application = models.ForeignKey(JobApplication, on_delete=models.CASCADE, related_name='interview_rounds')
    round_type = models.CharField(max_length=20, choices=ROUND_TYPE_CHOICES, default='OTHER')
    scheduled_at = models.DateTimeField(null=True, blank=True)
    interviewer = models.CharField(max_length=200, blank=True)
    feedback = models.TextField(blank=True)
    completed = models.BooleanField(default=False)

    class Meta:
        ordering = ['scheduled_at']

    def __str__(self):
        return f"{self.get_round_type_display()} - {self.application}"
