from pathlib import Path
import pandas as pd, joblib, json
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier,GradientBoostingClassifier
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,confusion_matrix
BASE=Path(__file__).resolve().parent.parent
p=BASE/'data/student_depression.csv'
if not p.exists(): raise SystemExit('Place the source CSV at data/student_depression.csv')
df=pd.read_csv(p)
features=['Gender','Age','Academic Pressure','CGPA','Study Satisfaction','Sleep Duration','Dietary Habits','Work/Study Hours','Financial Stress','Family History of Mental Illness']; y=df['Depression'].astype(int); X=df[features]
num=['Age','Academic Pressure','CGPA','Study Satisfaction','Work/Study Hours','Financial Stress']; cat=[c for c in features if c not in num]
pre=ColumnTransformer([('num',Pipeline([('imputer',SimpleImputer(strategy='median')),('scaler',StandardScaler())]),num),('cat',Pipeline([('imputer',SimpleImputer(strategy='most_frequent')),('onehot',OneHotEncoder(handle_unknown='ignore'))]),cat)])
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
mods={'Logistic Regression':LogisticRegression(max_iter=1500,class_weight='balanced',random_state=42),'Random Forest':RandomForestClassifier(n_estimators=220,max_depth=14,min_samples_leaf=3,class_weight='balanced',random_state=42,n_jobs=-1),'Gradient Boosting':GradientBoostingClassifier(random_state=42)}
res={}; pipes={}
for name,m in mods.items():
 pipe=Pipeline([('preprocess',pre),('model',m)]).fit(Xtr,ytr); pred=pipe.predict(Xte); prob=pipe.predict_proba(Xte)[:,1]; pipes[name]=pipe
 res[name]={'accuracy':accuracy_score(yte,pred),'precision':precision_score(yte,pred),'recall':recall_score(yte,pred),'f1':f1_score(yte,pred),'roc_auc':roc_auc_score(yte,prob),'confusion_matrix':confusion_matrix(yte,pred).tolist()}
best=max(res,key=lambda n:(res[n]['f1']+res[n]['roc_auc'])/2); joblib.dump(pipes[best],BASE/'ml/model.joblib'); print(best,res[best])
