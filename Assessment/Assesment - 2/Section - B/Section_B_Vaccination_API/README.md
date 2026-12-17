# Section B – Vaccination Booking API

## Requirements
Python 3.10+, Django, Django REST Framework, SQLite.

## Local setup (Windows CMD)
```bat
cd "C:\Users\Vidhya\OneDrive\Desktop\Python\Assessment\Django REST Framework\Section - B"
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
```
Edit `.env` and set a strong SECRET_KEY. The project loads `.env` automatically. Then:
```bat
python manage.py makemigrations
python manage.py migrate
python manage.py seed_slots
python manage.py create_staff_demo
python manage.py runserver
```
Default demo password created by the command is `StaffDemo@123`. Change it before sharing with your trainer:
```bat
python manage.py changepassword staff_demo
```

## API endpoints
- `GET /api/v1/slots/` public, paginated (3 per page)
- `GET /api/v1/slots/{id}/` public
- `POST /api/v1/bookings/` public
- Booking list/retrieve/update/delete: staff token required
- `POST /api/token/` obtain token
- `GET /api/v1/summary/` staff token required
- Admin: `/admin/`

## Postman
Import `postman/Section_B_Q1-Q11.postman_collection.json`. Set collection variables:
- `base_url` = `http://127.0.0.1:8000`
- `staff_username` = `staff_demo`
- `staff_password` = `StaffDemo@123`

Run requests in order Q1–Q11 against a fresh database. Q9 obtains and stores the token automatically.

## PythonAnywhere deployment (outline)
1. Upload/extract this project to your PythonAnywhere home directory.
2. Create a virtualenv and install `requirements.txt`.
3. In the Web tab create a manual-config Django app and set the source path to the project directory and virtualenv path.
4. Set environment variables in the WSGI file or PythonAnywhere environment settings: `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS=yourusername.pythonanywhere.com`.
5. Set `DJANGO_SETTINGS_MODULE=config.settings` in WSGI and ensure the project directory is on `sys.path`.
6. Run `python manage.py migrate`, `python manage.py collectstatic --noinput`, `python manage.py seed_slots`, and `python manage.py create_staff_demo --password 'YOUR_TRAINER_PASSWORD'` in a Bash console.
7. Reload the web app. Test the live URL and update the Postman `base_url`.

SQLite database and static files are stored in the project directory. Keep the secret key and demo password private.
