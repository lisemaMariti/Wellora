from django.contrib import admin
from django.urls import path,include
from accounts.views import register
admin.site.site_header='Wellora administration'
admin.site.site_title='Wellora'
urlpatterns=[path('register/',register,name='register'),path('admin/',admin.site.urls),path('accounts/',include('django.contrib.auth.urls')),path('',include('core.urls')),path('assessments/',include('assessments.urls')),path('analytics/',include('analytics_app.urls'))]
