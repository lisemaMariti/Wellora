from django.urls import path
from . import views
urlpatterns=[path('support/',views.wellbeing_support,name='wellbeing_support'),path('',views.home,name='home'),path('dashboard/',views.dashboard,name='dashboard'),path('my-record/',views.student_portal,name='student_portal'),path('students/',views.students,name='students'),path('students/<int:pk>/',views.student_detail,name='student_detail'),path('privacy/',views.privacy,name='privacy'),path('model/',views.model_info,name='model_info'),path('audit/',views.audit,name='audit')]
