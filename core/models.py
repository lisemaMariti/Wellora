from django.db import models
from django.contrib.auth.models import User
class Student(models.Model):
 student_code=models.CharField(max_length=30,unique=True)
 owner=models.OneToOneField(User,null=True,blank=True,on_delete=models.SET_NULL,related_name="student_record")
 age=models.PositiveSmallIntegerField()
 gender=models.CharField(max_length=20)
 created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.student_code
class AuditLog(models.Model):
 user=models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL)
 action=models.CharField(max_length=200)
 timestamp=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['-timestamp']
