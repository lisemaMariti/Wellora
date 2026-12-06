WELLORA — STUDENT WELLBEING EARLY WARNING SYSTEM
=================================================

PURPOSE
Wellora is a Django research demonstration for student self-assessments,
qualitative wellbeing indicators, private results, staff review, alerts,
follow-up, and reporting. Indicators are not clinical diagnoses.

SYSTEM REQUIREMENTS
- Windows 10/11 (PowerShell examples below)
- Python compatible with Django >=5.1,<6.0 and scikit-learn 1.8.0
- An internet browser such as Chrome or Edge
- Dependencies listed in requirements.txt
- SQLite database (included in Python)

SETUP (RUN FROM THE FOLDER CONTAINING manage.py)
1. Open PowerShell in the extracted Wellora folder.
2. Use the supplied virtual environment if it works on your computer,
   or create a fresh one (recommended when moving between computers):
      py -3.13 -m venv .venv
3. Install all project dependencies (including WhiteNoise for CSS):
      .\.venv\Scripts\python.exe -m pip install -r requirements.txt
4. Apply database migrations:
      .\.venv\Scripts\python.exe manage.py migrate
5. Create an administrator account if needed:
      .\.venv\Scripts\python.exe manage.py createsuperuser
6. Collect static assets (CSS and other static files):
      .\.venv\Scripts\python.exe manage.py collectstatic --noinput
7. Start Wellora:
      .\.venv\Scripts\python.exe manage.py runserver
8. Open http://127.0.0.1:8000/ in a browser.

If you prefer the existing venv folder instead of .venv, substitute
.\venv\Scripts\python.exe in the commands above. Run pip install
-r requirements.txt inside whichever environment you choose.

CSS / STATIC FILES
- Source stylesheet: static/css/app.css
- Template reference: {% static 'css/app.css' %} in templates/base.html
- Static URL: /static/
- WhiteNoise serves static assets even when DJANGO_DEBUG is not set.
- collectstatic copies the files into staticfiles/ and is required after
  installing the app or changing CSS. Restart the server after changes.
- If styling does not load, open http://127.0.0.1:8000/static/css/app.css
  and check that the page returns CSS instead of a 404 response.
- Refresh the browser with Ctrl+F5 if an older stylesheet is cached.
- No internet connection is required for the local CSS file. Google Fonts
  and Chart.js in the base template are CDN resources, so those particular
  fonts/charts may require internet access.

USER ACCOUNTS / ROLES
- Student: self-register at http://127.0.0.1:8000/register/
- Administrator: sign in at http://127.0.0.1:8000/admin/
- Staff: administrator provisions an account and assigns STAFF role in
  its associated Profile. Staff access is not self-registered.
- No universal or hard-coded password is supplied. Set passwords when
  creating accounts and share demonstration credentials separately.

TESTING
      .\.venv\Scripts\python.exe manage.py check
      .\.venv\Scripts\python.exe manage.py test accounts assessments
Use demonstration data only. Record actual test outcomes before reporting
any test as passed in the dissertation.

TROUBLESHOOTING
- ModuleNotFoundError: install dependencies in the Python environment
  actually used to run manage.py.
- Missing CSS: run collectstatic --noinput, then restart runserver.
- Port busy: run manage.py runserver 8001 and open localhost:8001.
- If the supplied venv is not portable, create a new .venv as above.
- The trained model is stored under ml/model.joblib; keep it with the app.

SECURITY / ETHICS
This is a research demonstration. Do not enter identifiable sensitive
student information without appropriate approvals, access controls,
security review and external model validation. For internet deployment,
configure a strong DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS, HTTPS and
production security settings. WhiteNoise serves static files only; it is
not a substitute for secure application hosting.
