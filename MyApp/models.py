from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    skills = models.CharField(max_length=300)
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)

    def __str__(self):
        return self.user.username


class Job(models.Model):
    title = models.CharField(max_length=100)
    skills_required = models.CharField(max_length=300)
    company_name = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Application(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=20,
        choices=[
            ('Applied', 'Applied'),
            ('Shortlisted', 'Shortlisted'),
            ('Rejected', 'Rejected')
        ],
        default='Applied'
    )

    def __str__(self):
        return f"{self.student.username} - {self.job.title}"
