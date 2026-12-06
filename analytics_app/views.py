import json
from django.shortcuts import render
from core.access import staff_required
from assessments.models import Assessment
@staff_required
def analytics(request):
    q=Assessment.objects.all()
    data={k:q.filter(risk_level=k).count() for k in ('LOW','MODERATE','ELEVATED')}
    return render(request,'core/analytics.html',{'data':data,'chart_counts':json.dumps(list(data.values())),'total':q.count()})
