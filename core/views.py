import json
from pathlib import Path
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .access import staff_required
from .models import Student, AuditLog
from assessments.models import Assessment, Alert

@login_required
def student_portal(request):
    if request.user.is_superuser or (hasattr(request.user,'profile') and request.user.profile.role in ('ADMIN','STAFF')):
        return redirect('dashboard')
    student=get_object_or_404(Student,owner=request.user)
    return render(request,'core/student_portal.html',{'student':student,'items':student.assessments.all()[:30]})

def home(request):
    if request.user.is_authenticated:
        from django.shortcuts import redirect
        return redirect('dashboard' if request.user.is_superuser or request.user.profile.role in ('ADMIN','STAFF') else 'student_portal')
    return render(request,'core/home.html')

@staff_required
def dashboard(request):
    qs=Assessment.objects.select_related('student','assessor')
    counts={k:qs.filter(risk_level=k).count() for k in ('LOW','MODERATE','ELEVATED')}
    open_alerts=Alert.objects.exclude(status='CLOSED').count()
    return render(request,'core/dashboard.html',{'total':qs.count(),'counts':counts,'open_alerts':open_alerts,'recent':qs[:6],'students_count':Student.objects.count(),'recent_alerts':Alert.objects.select_related('assessment__student').exclude(status='CLOSED').order_by('-updated_at')[:4], 'chart_counts':json.dumps([counts[k] for k in ('LOW','MODERATE','ELEVATED')])})

@staff_required
def students(request):
    q=request.GET.get('q','').strip()[:80]
    students=Student.objects.all().order_by('-created_at')
    if q: students=students.filter(Q(student_code__icontains=q)|Q(gender__icontains=q))
    return render(request,'core/students.html',{'students':students,'q':q})

@staff_required
def student_detail(request,pk):
    student=get_object_or_404(Student,pk=pk)
    return render(request,'core/student_detail.html',{'student':student,'items':student.assessments.select_related('assessor')[:20]})

def privacy(request): return render(request,'core/privacy.html')

@staff_required
def model_info(request):
    p=Path(__file__).resolve().parent.parent/'ml/model_metadata.json'
    meta=json.loads(p.read_text())
    return render(request,'core/model_info.html',{'meta':meta,'selected':meta['metrics'][meta['selected_model']]})

@staff_required
def audit(request):
    if not (request.user.is_superuser or (hasattr(request.user,'profile') and request.user.profile.role=='ADMIN')):
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied
    return render(request,'core/audit.html',{'logs':AuditLog.objects.select_related('user')[:100]})


def wellbeing_support(request):
    return render(request,'core/wellbeing_support.html')
