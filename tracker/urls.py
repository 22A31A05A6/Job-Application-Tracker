from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('applications/new/', views.application_create, name='application_create'),
    path('applications/<int:pk>/', views.application_detail, name='application_detail'),
    path('applications/<int:pk>/edit/', views.application_edit, name='application_edit'),
    path('applications/<int:pk>/delete/', views.application_delete, name='application_delete'),
    path('applications/<int:pk>/quick-status/', views.application_quick_status, name='application_quick_status'),

    path('applications/<int:pk>/interviews/add/', views.interview_round_create, name='interview_round_create'),
    path('applications/<int:pk>/interviews/<int:round_pk>/delete/', views.interview_round_delete, name='interview_round_delete'),

    path('companies/', views.company_list, name='company_list'),
    path('companies/new/', views.company_create, name='company_create'),
    path('companies/<int:pk>/edit/', views.company_edit, name='company_edit'),
    path('companies/<int:pk>/delete/', views.company_delete, name='company_delete'),
]
