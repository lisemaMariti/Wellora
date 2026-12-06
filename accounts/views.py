from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.db import transaction
from django.contrib.auth.decorators import login_required
from .forms import StudentRegistrationForm
from core.models import Student
import secrets


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form=StudentRegistrationForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        with transaction.atomic():
            user=form.save(commit=False)
            user.email=form.cleaned_data['email']
            user.is_staff=False
            user.save()
            user.profile.role='STUDENT'
            user.profile.save(update_fields=['role'])
            # Never accept a student code from a public registration request.
            while True:
                code='WL-'+secrets.token_hex(6).upper()
                if not Student.objects.filter(student_code=code).exists():break
            Student.objects.create(student_code=code,owner=user,age=18,gender='Unspecified')
        login(request,user)
        messages.success(request,'Your account has been created successfully.')
        return redirect('dashboard')
    return render(request,'registration/register.html',{'form':form})
