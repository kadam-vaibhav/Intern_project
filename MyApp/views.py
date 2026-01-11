from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import StudentProfile, Job, Application

def home(request):
    return render(request, "student/home.html")


# 1. Registration
def student_register(request):
    if request.method == "POST":
        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        StudentProfile.objects.create(
            user=user,
            skills=request.POST['skills']
        )
        return redirect('student_login')
    return render(request, 'student/register.html')


# 2. Login
def student_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('student_profile')
    return render(request, 'student/login.html')


# 3. Profile & Skill Management
@login_required
def student_profile(request):
    profile = StudentProfile.objects.get(user=request.user)
    if request.method == "POST":
        profile.skills = request.POST['skills']
        if 'resume' in request.FILES:
            profile.resume = request.FILES['resume']
        profile.save()
    return render(request, 'student/profile.html', {'profile': profile})


# 4. Smart Job Recommendation + Apply
@login_required
def student_jobs(request):
    profile = StudentProfile.objects.get(user=request.user)
    jobs = Job.objects.all()

    recommended_jobs = []
    for job in jobs:
        if profile.skills.lower() in job.skills_required.lower():
            recommended_jobs.append(job)

    return render(request, 'student/jobs.html', {
        'jobs': jobs,
        'recommended_jobs': recommended_jobs
    })


# 5. Apply Job
@login_required
def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)
    Application.objects.create(
        student=request.user,
        job=job
    )
    return redirect('applications')


# 6. Track Application Status
@login_required
def applications(request):
    apps = Application.objects.filter(student=request.user)
    return render(request, 'student/applications.html', {'apps': apps})
