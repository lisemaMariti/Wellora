from pathlib import Path
import json,joblib,pandas as pd
BASE=Path(__file__).resolve().parent.parent/'ml'
MODEL=joblib.load(BASE/'model.joblib'); META=json.loads((BASE/'model_metadata.json').read_text())
def predict(data):
 row=pd.DataFrame([{'Gender':data['gender'],'Age':data['age'],'Academic Pressure':data['academic_pressure'],'CGPA':data['cgpa'],'Study Satisfaction':data['study_satisfaction'],'Sleep Duration':data['sleep_duration'],'Dietary Habits':data['dietary_habits'],'Work/Study Hours':data['work_study_hours'],'Financial Stress':data['financial_stress'],'Family History of Mental Illness':data['family_history']}])
 p=float(MODEL.predict_proba(row)[0,1]); low=META['risk_thresholds']['low_below']; mod=META['risk_thresholds']['moderate_below']
 level='LOW' if p<low else ('MODERATE' if p<mod else 'ELEVATED')
 return p,level
