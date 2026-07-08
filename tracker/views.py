from django.contrib import messages
from django.db.models import Q, Count
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Company, JobApplication, InterviewRound
from .forms import JobApplicationForm, CompanyForm, InterviewRoundForm


def dashboard(request):
    applications = JobApplication.objects.select_related('company').all()

    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    remote = request.GET.get('remote', '').strip()
    sort = request.GET.get('sort', '-updated_at').strip()

    if query:
        applications = applications.filter(
            Q(role_title__icontains=query) |
            Q(company__name__icontains=query) |
            Q(location__icontains=query) |
            Q(notes__icontains=query)
        )

    if status:
        applications = applications.filter(status=status)

    if remote == 'yes':
        applications = applications.filter(remote=True)
    elif remote == 'no':
        applications = applications.filter(remote=False)

    allowed_sorts = {'-updated_at', 'updated_at', 'deadline', '-deadline', 'role_title', '-role_title', 'company__name'}
    if sort in allowed_sorts:
        applications = applications.order_by(sort)

    status_counts = dict(
        JobApplication.objects.values_list('status').annotate(c=Count('id')).values_list('status', 'c')
    )

    context = {
        'applications': applications,
        'query': query,
        'status': status,
        'remote': remote,
        'sort': sort,
        'status_choices': JobApplication.STATUS_CHOICES,
        'status_counts': status_counts,
        'total_count': JobApplication.objects.count(),
    }

    if request.headers.get('HX-Request') == 'true' or request.GET.get('partial') == '1':
        return render(request, 'tracker/_application_table.html', context)

    return render(request, 'tracker/dashboard.html', context)


def application_detail(request, pk):
    application = get_object_or_404(JobApplication.objects.select_related('company'), pk=pk)
    rounds = application.interview_rounds.all()
    round_form = InterviewRoundForm()
    return render(request, 'tracker/application_detail.html', {
        'application': application,
        'rounds': rounds,
        'round_form': round_form,
    })


def application_create(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            application = form.save()
            messages.success(request, f'Added application: {application.role_title} at {application.company.name}')
            return redirect('application_detail', pk=application.pk)
    else:
        form = JobApplicationForm()

    return render(request, 'tracker/application_form.html', {'form': form, 'is_new': True})


def application_edit(request, pk):
    application = get_object_or_404(JobApplication, pk=pk)
    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application updated.')
            return redirect('application_detail', pk=application.pk)
    else:
        form = JobApplicationForm(instance=application)

    return render(request, 'tracker/application_form.html', {'form': form, 'is_new': False, 'application': application})


@require_POST
def application_delete(request, pk):
    application = get_object_or_404(JobApplication, pk=pk)
    name = f'{application.role_title} at {application.company.name}'
    application.delete()
    messages.success(request, f'Deleted application: {name}')
    return redirect('dashboard')


@require_POST
def application_quick_status(request, pk):
    application = get_object_or_404(JobApplication, pk=pk)
    new_status = request.POST.get('status')
    valid_statuses = dict(JobApplication.STATUS_CHOICES)
    if new_status in valid_statuses:
        application.status = new_status
        application.save(update_fields=['status', 'updated_at'])
        return JsonResponse({
            'ok': True,
            'status': new_status,
            'status_display': valid_statuses[new_status],
            'status_color': application.status_color,
        })
    return JsonResponse({'ok': False, 'error': 'Invalid status'}, status=400)


def company_list(request):
    companies = Company.objects.annotate(app_count=Count('applications')).order_by('name')
    query = request.GET.get('q', '').strip()
    if query:
        companies = companies.filter(Q(name__icontains=query) | Q(location__icontains=query))
    return render(request, 'tracker/company_list.html', {'companies': companies, 'query': query})


def company_create(request):
    if request.method == 'POST':
        form = CompanyForm(request.POST)
        if form.is_valid():
            company = form.save()
            messages.success(request, f'Added company: {company.name}')
            return redirect('company_list')
    else:
        form = CompanyForm()
    return render(request, 'tracker/company_form.html', {'form': form, 'is_new': True})


def company_edit(request, pk):
    company = get_object_or_404(Company, pk=pk)
    if request.method == 'POST':
        form = CompanyForm(request.POST, instance=company)
        if form.is_valid():
            form.save()
            messages.success(request, 'Company updated.')
            return redirect('company_list')
    else:
        form = CompanyForm(instance=company)
    return render(request, 'tracker/company_form.html', {'form': form, 'is_new': False, 'company': company})


@require_POST
def company_delete(request, pk):
    company = get_object_or_404(Company, pk=pk)
    name = company.name
    company.delete()
    messages.success(request, f'Deleted company: {name}')
    return redirect('company_list')


@require_POST
def interview_round_create(request, pk):
    application = get_object_or_404(JobApplication, pk=pk)
    form = InterviewRoundForm(request.POST)
    if form.is_valid():
        round_obj = form.save(commit=False)
        round_obj.application = application
        round_obj.save()
        messages.success(request, 'Interview round added.')
    else:
        messages.error(request, 'Could not add interview round.')
    return redirect('application_detail', pk=application.pk)


@require_POST
def interview_round_delete(request, pk, round_pk):
    round_obj = get_object_or_404(InterviewRound, pk=round_pk, application_id=pk)
    round_obj.delete()
    messages.success(request, 'Interview round removed.')
    return redirect('application_detail', pk=pk)
