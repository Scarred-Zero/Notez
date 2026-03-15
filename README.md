# Notez

Notez is a Django-based note-taking application. It provides a RESTful API for managing notes, built with Django and Django REST Framework.

## Features
- User authentication and management
- CRUD operations for notes
- RESTful API endpoints
- SQLite database (default)

## Project Structure
```
requirements.txt
mynotez/
    db.sqlite3
    manage.py
    api/
        __init__.py
        admin.py
        apps.py
        models.py
        resources.py
        tests.py
        views.py
        migrations/
    mynotez/
        __init__.py
        asgi.py
        settings.py
        urls.py
        wsgi.py
```

- **requirements.txt**: Python dependencies for the project.
- **mynotez/**: Main Django project folder.
  - **db.sqlite3**: SQLite database file.
  - **manage.py**: Django management script.
  - **api/**: Django app for the API.
    - **models.py**: Database models for notes.
    - **views.py**: API views and endpoints.
    - **resources.py**: (Likely) API resource definitions.
    - **admin.py**: Django admin configuration.
    - **apps.py**: App configuration.
    - **tests.py**: Unit tests for the API.
    - **migrations/**: Database migrations.
  - **mynotez/**: Django project settings and configuration.
    - **settings.py**: Project settings.
    - **urls.py**: URL routing.
    - **asgi.py/wsgi.py**: ASGI/WSGI entry points.

## Setup Instructions
1. **Clone the repository**
2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Apply migrations**
   ```bash
   python mynotez/manage.py migrate
   ```
5. **Run the development server**
   ```bash
   python mynotez/manage.py runserver
   ```

## Usage
- Access the API at `http://localhost:8000/` (default)
- Use tools like Postman or curl to interact with the API endpoints.

## Testing
Run tests with:
```bash
python mynotez/manage.py test
```

## License
Specify your license here.
