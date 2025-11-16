# Hospital Website

This is a Django-based sample hospital website built for learning and demo purposes.

Below are step-by-step instructions in Urdu and English for cloning the repo, setting it up locally, and a short note on how this project was created.

---

## 1) Git Clone (GitHub se project download karna)

HTTPS (recommended if you don't use SSH keys):

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

SSH (agar aapne SSH keys setup ki hui hain):

```bash
git clone git@github.com:<your-username>/<your-repo>.git
cd <your-repo>
```

Urdu: Repository ko clone karne ke baad project folder me chalayen (`cd <your-repo>`).

---

## 2) Local setup and run (Windows PowerShell commands)

1. Create and activate virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies (if you have `requirements.txt`) otherwise install Django:

```powershell
pip install -r requirements.txt
# agar requirements.txt nahin hai:
pip install django
```

3. Apply migrations (create database tables):

```powershell
python manage.py migrate
```

4. (Optional) Create superuser for admin:

```powershell
python manage.py createsuperuser
```

5. Run development server:

```powershell
python manage.py runserver
# Open http://127.0.0.1:8000/ in your browser
```

Urdu: Virtual environment banane ke baad `migrate` chalayein, phir `runserver` se site local machine par chal sakti hai.

---

## 3) How this project was created (short)

- Project initialized with `django-admin startproject hospital_website`.
- An app named `main` created with `python manage.py startapp main`.
- Templates saved under `main/templates/main/` and static CSS under `main/static/main/css/`.
- Views are in `main/views.py` and URL routes in `main/urls.py` (included from project `urls.py`).
- Authentication uses Django's built-in auth (`authenticate`, `login`, `logout`) and users are stored in `db.sqlite3`.

Urdu: Ye project Django se banaaya gaya hai. `views.py` me logic, `templates/` me HTML, aur `static/` me CSS rakhi gai hai.

---

## 4) Notes & troubleshooting

- If you see `ModuleNotFoundError: No module named 'django'` make sure venv active and run `pip install django`.
- If Django reports unapplied migrations: run `python manage.py migrate`.
- Database file is `db.sqlite3` (ignored by `.gitignore` so don't commit it).

---

If you want, I can also add a `requirements.txt`, set up a GitHub Actions CI workflow, or prepare the repo for pushing to GitHub (create remote and push). Tell me which option you prefer.

