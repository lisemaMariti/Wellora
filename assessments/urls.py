from django.urls import path
from . import views
from .import_views import import_assessments
urlpatterns=[path('my-results/<int:pk>/',views.my_assessment_result,name='my_assessment_result'),path('import/',import_assessments,name='import_assessments'),path('new/',views.new_assessment,name='new_assessment'),path('result/<int:pk>/',views.assessment_result,name='assessment_result'),path('history/',views.history,name='assessment_history'),path('alerts/',views.alerts,name='alerts'),path('alerts/<int:pk>/',views.alert_detail,name='alert_detail')]
