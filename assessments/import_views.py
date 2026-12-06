import csv,io
from django.shortcuts import render,redirect
from django.contrib import messages
from django.db import transaction
from core.access import staff_required
from core.models import Student,AuditLog
from .forms import AssessmentForm
from .import_forms import ImportForm
from .models import Assessment,Alert
from .ml_service import predict

@staff_required
def import_assessments(request):
    form=ImportForm(request.POST or None,request.FILES or None)
    errors=[]
    if request.method=='POST' and form.is_valid():
        try:
            text=form.cleaned_data['file'].read().decode('utf-8-sig')
            reader=csv.DictReader(io.StringIO(text))
            required=set(AssessmentForm().fields)
            if not reader.fieldnames or set(reader.fieldnames)!=required:
                errors.append('CSV column names must match the provided template exactly.')
            else:
                rows=list(reader)
                if not rows or len(rows)>200:errors.append('Provide between 1 and 200 rows.')
                clean=[];codes=set()
                for number,row in enumerate(rows,2):
                    if None in row or any(v is None for v in row.values()):
                        errors.append(f'Row {number}: incorrect number of columns.');continue
                    rf=AssessmentForm(row)
                    if not rf.is_valid():
                        errors.append(f'Row {number}: invalid or missing values.');continue
                    d=rf.cleaned_data
                    if d['student_code'] in codes:
                        errors.append(f'Row {number}: duplicate student reference.');continue
                    codes.add(d['student_code']);clean.append(d)
                existing={s.student_code:s for s in Student.objects.filter(student_code__in=codes)}
                for d in clean:
                    student=existing.get(d['student_code'])
                    if student and (student.owner_id or student.age!=d['age'] or student.gender!=d['gender']):
                        errors.append('A student reference conflicts with an existing record.')
                        break
                predictions=[]
                if not errors:
                    try:predictions=[predict(d) for d in clean]
                    except Exception:errors.append('Model processing is temporarily unavailable.')
                if not errors:
                    with transaction.atomic():
                        for d,(p,level) in zip(clean,predictions):
                            student,_=Student.objects.get_or_create(student_code=d['student_code'],defaults={'age':d['age'],'gender':d['gender']})
                            a=Assessment.objects.create(student=student,assessor=request.user,academic_pressure=d['academic_pressure'],cgpa=d['cgpa'],study_satisfaction=d['study_satisfaction'],sleep_duration=d['sleep_duration'],dietary_habits=d['dietary_habits'],work_study_hours=d['work_study_hours'],financial_stress=d['financial_stress'],family_history=d['family_history'],risk_probability=p,risk_level=level)
                            if level=='ELEVATED':Alert.objects.create(assessment=a)
                        AuditLog.objects.create(user=request.user,action='Validated CSV assessments imported')
                    messages.success(request,f'{len(clean)} assessments imported successfully.')
                    return redirect('assessment_history')
        except (UnicodeError,csv.Error,ValueError):
            errors.append('The file could not be read as a valid UTF-8 CSV.')
    return render(request,'assessments/import.html',{'form':form,'errors':errors})
