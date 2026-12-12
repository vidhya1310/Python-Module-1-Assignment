# DSectionD — D Section D (AI-Augmented Learning)

Complete standalone Django project with SQLite database, sample data, automated tests, and assignment submission files.

## Folder Structure

- `DSectionD/` — Django project settings and root URL configuration
- `myapp/` — Django app containing `Restaurant` and `MenuItem` models, API view, URLs, and 13 automated tests
- `D_Section_D_Submission/` — All 6 required assignment deliverable files:
  - `01_AI_Prompt.txt`
  - `02_AI_Original_Code.py`
  - `03_Corrected_Code.py`
  - `04_URL_Configuration.py`
  - `05_Testing_Report.txt`
  - `06_Changes_Explanation.txt`
- `db.sqlite3` — Pre-migrated SQLite database with sample restaurants, menu items, and admin user

## Sample Login Credentials

- **Admin / Demo User:** `admin`
- **Password:** `admin123`

## How to Run

1. Run automated tests:
   ```powershell
   python manage.py test -v 2
   ```

2. Start the Django server:
   ```powershell
   python manage.py runserver
   ```

3. Log in at `http://127.0.0.1:8000/admin/` (so your browser session is authenticated), then test:
   - `http://127.0.0.1:8000/api/menu/1/`
   - `http://127.0.0.1:8000/api/menu/1/?max_price=200`
   - `http://127.0.0.1:8000/api/menu/9999/`
