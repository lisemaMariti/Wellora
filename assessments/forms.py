from django import forms
class AssessmentForm(forms.Form):
    student_code=forms.CharField(max_length=30,label='Pseudonymised student code',help_text='Use a generated code, not a student name or ID number.')
    gender=forms.ChoiceField(choices=[('Male','Male'),('Female','Female')])
    age=forms.IntegerField(min_value=16,max_value=80)
    academic_pressure=forms.IntegerField(min_value=0,max_value=5,label='Academic pressure (0–5)')
    cgpa=forms.FloatField(min_value=0,max_value=10,label='CGPA (0–10)')
    study_satisfaction=forms.IntegerField(min_value=0,max_value=5,label='Study satisfaction (0–5)')
    sleep_duration=forms.ChoiceField(choices=[('Less than 5 hours','Less than 5 hours'),('5-6 hours','5–6 hours'),('7-8 hours','7–8 hours'),('More than 8 hours','More than 8 hours')])
    dietary_habits=forms.ChoiceField(choices=[('Healthy','Healthy'),('Moderate','Moderate'),('Unhealthy','Unhealthy')])
    work_study_hours=forms.FloatField(min_value=0,max_value=24,label='Work / study hours per day')
    financial_stress=forms.IntegerField(min_value=1,max_value=5,label='Financial stress (1–5)')
    family_history=forms.ChoiceField(choices=[('Yes','Yes'),('No','No')],label='Family history of mental illness')
    def __init__(self,*args,student_mode=False,**kwargs):
        super().__init__(*args,**kwargs)
        if student_mode:
            self.fields.pop('student_code')
    def clean_student_code(self):
        return self.cleaned_data['student_code'].strip().upper()
