from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),   # 👈 THIS FIXES 404
    path('student/register/', views.student_register, name='student_register'),
    path('student/login/', views.student_login, name='student_login'),
    path('student/profile/', views.student_profile, name='student_profile'),
    path('student/jobs/', views.student_jobs, name='student_jobs'),
    path('student/apply/<int:job_id>/', views.apply_job, name='apply_job'),
    path('student/applications/', views.applications, name='applications'),
]
