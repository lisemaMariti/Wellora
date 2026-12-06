from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.db import transaction
from core.access import staff_required
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import HttpResponseForbidden
from core.models import Student,AuditLog
from .models import Assessment,Alert,FollowUp
from .forms import AssessmentForm
from .ml_service import predict

@login_required
def new_assessment(request):
    is_staff=request.user.is_superuser or (hasattr(request.user,'profile') and request.user.profile.role in ('ADMIN','STAFF'))
    if not is_staff and (not hasattr(request.user,'profile') or request.user.profile.role!='STUDENT'):
        raise PermissionDenied
    form=AssessmentForm(request.POST or None,student_mode=not is_staff)
    if request.method=='POST' and form.is_valid():
        d=form.cleaned_data
        try:
            p,level=predict(d)
        except Exception:
            form.add_error(None,'Assessment processing is temporarily unavailable. Please try again later.')
        else:
            with transaction.atomic():
                if is_staff:
                    student=Student.objects.filter(student_code=d['student_code']).first()
                    if student and student.owner_id:
                        form.add_error('student_code','This reference belongs to a registered student; ask the student to submit their own assessment.')
                        return render(request,'assessments/form.html',{'form':form})
                    if student is None:
                        student=Student.objects.create(student_code=d['student_code'],age=d['age'],gender=d['gender'])
                    elif student.age!=d['age'] or student.gender!=d['gender']:
                        form.add_error('student_code','The reference does not match the existing record.')
                        return render(request,'assessments/form.html',{'form':form})
                else:
                    student=get_object_or_404(Student,owner=request.user)
                    if student.gender=='Unspecified':
                        student.age=d['age'];student.gender=d['gender'];student.save(update_fields=['age','gender'])
                    elif student.age!=d['age'] or student.gender!=d['gender']:
                        form.add_error(None,'The demographic details do not match your existing record. Please contact support.')
                        return render(request,'assessments/form.html',{'form':form})
                a=Assessment.objects.create(student=student,assessor=request.user,academic_pressure=d['academic_pressure'],cgpa=d['cgpa'],study_satisfaction=d['study_satisfaction'],sleep_duration=d['sleep_duration'],dietary_habits=d['dietary_habits'],work_study_hours=d['work_study_hours'],financial_stress=d['financial_stress'],family_history=d['family_history'],risk_probability=p,risk_level=level)
                if level=='ELEVATED':Alert.objects.create(assessment=a)
                AuditLog.objects.create(user=request.user,action='Assessment submitted')
            messages.success(request,'Assessment submitted successfully.')
            return redirect('assessment_result',pk=a.pk) if is_staff else redirect('my_assessment_result',pk=a.pk)
    return render(request,'assessments/form.html',{'form':form})

@staff_required
def assessment_result(request,pk):
    return render(request,'assessments/result.html',{'a':get_object_or_404(Assessment.objects.select_related('student'),pk=pk)})

@staff_required
def history(request):
    return render(request,'assessments/history.html',{'items':Assessment.objects.select_related('student','assessor')[:150]})

@staff_required
def alerts(request):
    status=request.GET.get('status','')
    items=Alert.objects.select_related('assessment__student').order_by('-updated_at')
    if status in dict(Alert.STATUS): items=items.filter(status=status)
    return render(request,'assessments/alerts.html',{'alerts':items,'selected_status':status,'statuses':Alert.STATUS})

@staff_required
def alert_detail(request,pk):
    alert=get_object_or_404(Alert.objects.select_related('assessment__student'),pk=pk)
    if request.method=='POST':
        status=request.POST.get('status','')
        note=request.POST.get('note','').strip()
        if status not in dict(Alert.STATUS):
            messages.error(request,'Please choose a valid review status.')
        elif len(note)>3000:
            messages.error(request,'Follow-up notes must be shorter than 3000 characters.')
        else:
            with transaction.atomic():
                alert.status=status
                alert.save(update_fields=['status','updated_at'])
                if note: FollowUp.objects.create(alert=alert,user=request.user,note=note)
                AuditLog.objects.create(user=request.user,action='Alert review updated')
            messages.success(request,'Review saved successfully.')
            return redirect('alert_detail',pk=pk)
    return render(request,'assessments/alert_detail.html',{'alert':alert})


@login_required
def my_assessment_result(request,pk):
    # Ownership is enforced in the database query, not just by hiding navigation.
    if request.user.is_superuser or (hasattr(request.user,'profile') and request.user.profile.role in ('ADMIN','STAFF')):
        raise PermissionDenied
    assessment=get_object_or_404(
        Assessment.objects.select_related('student'),
        pk=pk, student__owner=request.user
    )
    return render(request,'assessments/student_result.html',{'a':assessment})
