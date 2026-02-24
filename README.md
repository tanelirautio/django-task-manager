# Task Tracker (Django)

A simple Django app for tracking tasks with status, priority, and due dates. The list view is the homepage and task management happens in the Django admin.

**Features**
- Task model with status (To do / Doing / Done), priority (Low / Medium / High), and optional due date.
- Homepage at `/` shows tasks ordered by status, priority, due date, and creation time.
- Admin UI at `/admin/` for creating and managing tasks.

**Quickstart**
1. Create and activate a virtual environment.
2. Install dependencies (Django 6.x).
3. Run migrations:
   ```powershell
   python manage.py migrate
   ```
4. Create an admin user:
   ```powershell
   python manage.py createsuperuser
   ```
5. Start the dev server:
   ```powershell
   python manage.py runserver
   ```

Then visit `http://127.0.0.1:8000/` for the task list and `http://127.0.0.1:8000/admin/` for the admin.

**Project Structure**
- `config/`: Django project settings and root URLs.
- `tracker/`: Task app (models, views, templates).
- `db.sqlite3`: Default SQLite database.
