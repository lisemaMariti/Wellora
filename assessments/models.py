from django.db import models
from django.contrib.auth.models import User
from core.models import Student
class Assessment(models.Model):
 student=models.ForeignKey(Student,on_delete=models.CASCADE,related_name='assessments')
 assessor=models.ForeignKey(User,null=True,on_delete=models.SET_NULL)
 academic_pressure=models.FloatField(); cgpa=models.FloatField(); study_satisfaction=models.FloatField()
 sleep_duration=models.CharField(max_length=40); dietary_habits=models.CharField(max_length=30)
 work_study_hours=models.FloatField(); financial_stress=models.FloatField(); family_history=models.CharField(max_length=10)
 risk_probability=models.FloatField(); risk_level=models.CharField(max_length=12); model_version=models.CharField(max_length=20,default='1.0.0')
 created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['-created_at']
class Alert(models.Model):
 STATUS=[('NEW','New'),('REVIEW','Under Review'),('FOLLOWUP','Follow-up Required'),('CLOSED','Reviewed/Closed')]
 assessment=models.OneToOneField(Assessment,on_delete=models.CASCADE,related_name='alert')
 status=models.CharField(max_length=10,choices=STATUS,default='NEW'); notes=models.TextField(blank=True); updated_at=models.DateTimeField(auto_now=True)
class FollowUp(models.Model):
 alert=models.ForeignKey(Alert,on_delete=models.CASCADE,related_name='followups'); user=models.ForeignKey(User,null=True,on_delete=models.SET_NULL); note=models.TextField(); created_at=models.DateTimeField(auto_now_add=True)
