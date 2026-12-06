from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from core.models import Student
class RegistrationTests(TestCase):
    def test_register_student_and_private_code(self):
        response=self.client.post(reverse('register'),{'username':'student1','email':'student@example.com','password1':'StrongPass%9372','password2':'StrongPass%9372'})
        self.assertEqual(response.status_code,302)
        user=User.objects.get(username='student1')
        self.assertEqual(user.profile.role,'STUDENT')
        self.assertTrue(Student.objects.filter(owner=user).exists())
    def test_student_cannot_view_staff_pages(self):
        user=User.objects.create_user('student2',password='StrongPass%9372')
        user.profile.role='STUDENT';user.profile.save()
        Student.objects.create(student_code='WL-TEST01',owner=user,age=18,gender='Unspecified')
        self.client.force_login(user)
        for url in ('students','assessment_history','alerts','import_assessments'):
            self.assertNotEqual(self.client.get(reverse(url)).status_code,200)
