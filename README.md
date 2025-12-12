# Django User Management (MySQL)

A Django-based User Management CRUD application with role-based admin panels and activity tracking.
This project uses MySQL 8.0 as the database backend and a custom `accounts` app which implements:
- multiple admin roles (super-admin, admin, hr, vc, chairman) and normal users (customers),
- role-based CRUD controls,
- activity logging (login/logout/profile updates),
- admin and site favicons (admin uses `static/icons/admin.ico`, site uses `static/favicon.ico`),
- Bootstrap 5 frontend.

> NOTE: This README assumes you are running the project locally for development on Windows. Adjust commands for Linux/macOS.

---

## Quick summary of files & structure

usermgmt/ # Django project
├─ accounts/ # accounts app (models, views, templates)
├─ templates/ # project templates (base.html, admin/...)
├─ static/ # static assets (favicon.ico, icons/admin.ico, css, js)
manage.py
requirements.txt
.env # (not committed) environment variables
README.md
.gitignore

yaml
Copy code

---

## Prerequisites

- Python 3.10+ (or 3.11 where supported)
- pip
- MySQL 8.0 server running locally or accessible remotely
- (Recommended) A virtual environment (`venv`)
- Optional: Image/Pillow utilities if you need to convert PNG→ICO locally

---

## Environment variables

Create a `.env` file in the project root (this file **must not** be committed). Example `.env`:

```env
DJANGO_SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=usermgmtdb
DB_USER=usermgr
DB_PASSWORD=your_db_password
DB_HOST=127.0.0.1
DB_PORT=3306
Make sure your MySQL database usermgmtdb exists and usermgr has the necessary privileges (CREATE, ALTER, INSERT, UPDATE, DELETE, SELECT).

Setup (Windows PowerShell)
Clone the repo (or copy project files) and open the project root (where manage.py is).

Create & activate virtualenv:

powershell
Copy code
python -m venv venv
.\venv\Scripts\activate
Install required packages:

powershell
Copy code
pip install -r requirements.txt
If you don't have requirements.txt, install at least:
Django, mysqlclient (or PyMySQL if preferred), python-dotenv, and Pillow (optional).

Example:

powershell
Copy code
pip install Django mysqlclient python-dotenv Pillow
Configure MySQL:

Create database: CREATE DATABASE usermgmtdb CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

Create DB user (optional) and grant rights if needed.

Run migrations:

powershell
Copy code
python manage.py makemigrations
python manage.py migrate
Create superuser:

powershell
Copy code
python manage.py createsuperuser
Collect static (for production) / ensure static files available in development:

powershell
Copy code
python manage.py collectstatic
Run the dev server:

powershell
Copy code
python manage.py runserver
Open http://127.0.0.1:8000/ and http://127.0.0.1:8000/admin/

Important development notes
Custom user model: This project uses a custom AUTH_USER_MODEL (accounts.User). If you change fields, update forms and migrations accordingly.

Activity model: The accounts.Activity model logs login/logout and profile updates. Make sure you run migrations for accounts to create the accounts_activity table.

Signals: Login/logout/profile-update signals write Activity rows. If the DB is unavailable during startup, Django may raise DB errors; ensure migrations run before heavy testing.

Favicon:

Site favicon: static/favicon.ico

Admin favicon: static/icons/admin.ico

The admin template override (templates/admin/base_site.html) handles admin favicon. The site base (templates/base.html) contains the logic to load the correct favicon as well.

Static: In development DEBUG=True and Django serves static from static/. In production configure a proper static host (Nginx / S3 / CDN) and collectstatic.

Troubleshooting
ModuleNotFoundError: No module named 'django' — activate venv & install requirements.

Table 'usermgmtdb.accounts_activity' doesn't exist — run makemigrations and migrate for accounts.

MySQL permission errors — make sure the DB user has appropriate privileges on the database.

Template errors (e.g. TemplateDoesNotExist) — verify templates are in templates/ and TEMPLATES[0]['DIRS'] includes that folder.

Recommended git workflow
Keep .env and venv/ out of version control.

Commit migrations (accounts/migrations/) so teammates can run migrate.

Use feature branches for role/permission changes and test migrations in CI before merging.

Further improvements (TODO)
Add unit tests for role-based permissions & views.

Add export/import fixtures to quickly populate sample users.

Add fine-grained permissions and admin dashboards for HR & VC roles.

Add audit trail rotation/cleanup jobs for Activity table.


