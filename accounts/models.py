from django.db import models
from django.contrib.auth.models import User
class Profile(models.Model):
 ROLE_CHOICES=[('ADMIN','Administrator'),('STAFF','Authorised University Personnel'),('STUDENT','Student')]
 user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='profile')
 role=models.CharField(max_length=12,choices=ROLE_CHOICES,default='STAFF')
 def __str__(self): return f'{self.user.username} - {self.get_role_display()}'
