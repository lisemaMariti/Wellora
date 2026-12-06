from django.test import SimpleTestCase
from .forms import AssessmentForm
class ValidationTests(SimpleTestCase):
    def test_invalid_range_rejected(self):
        data={'student_code':'TEST001','gender':'Male','age':20,'academic_pressure':3,'cgpa':15,'study_satisfaction':2,'sleep_duration':'7-8 hours','dietary_habits':'Healthy','work_study_hours':6,'financial_stress':3,'family_history':'No'}
        form=AssessmentForm(data)
        self.assertFalse(form.is_valid())
        self.assertIn('cgpa',form.errors)
    def test_missing_required_field_rejected(self):
        self.assertFalse(AssessmentForm({}).is_valid())
    def test_student_cannot_set_code(self):
        self.assertNotIn('student_code',AssessmentForm(student_mode=True).fields)


from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from core.models import Student
from .models import Assessment

class StudentResultAccessTests(TestCase):
    def setUp(self):
        self.student_a=User.objects.create_user(username='student_a',password='SafePass123!')
        self.student_b=User.objects.create_user(username='student_b',password='SafePass123!')
        self.student_a.profile.role='STUDENT'; self.student_a.profile.save()
        self.student_b.profile.role='STUDENT'; self.student_b.profile.save()
        record=Student.objects.create(student_code='WLA100',owner=self.student_a,age=20,gender='Female')
        self.assessment=Assessment.objects.create(student=record,assessor=self.student_a,academic_pressure=3,cgpa=7.0,study_satisfaction=3,sleep_duration='7-8 hours',dietary_habits='Healthy',work_study_hours=4,financial_stress=2,family_history='No',risk_probability=0.52,risk_level='MODERATE')

    def test_student_sees_own_interpreted_result(self):
        self.client.force_login(self.student_a)
        response=self.client.get(reverse('my_assessment_result',args=[self.assessment.pk]))
        self.assertEqual(response.status_code,200)
        self.assertContains(response,'Moderate indicator')
        self.assertContains(response,'not a diagnosis')
        self.assertNotContains(response,'52%')

    def test_other_student_cannot_read_result(self):
        self.client.force_login(self.student_b)
        response=self.client.get(reverse('my_assessment_result',args=[self.assessment.pk]))
        self.assertEqual(response.status_code,404)

    def test_anonymous_user_redirected_to_login(self):
        response=self.client.get(reverse('my_assessment_result',args=[self.assessment.pk]))
        self.assertEqual(response.status_code,302)

    def test_student_portal_links_to_own_result(self):
        self.client.force_login(self.student_a)
        response=self.client.get(reverse('student_portal'))
        self.assertContains(response,reverse('my_assessment_result',args=[self.assessment.pk]))
