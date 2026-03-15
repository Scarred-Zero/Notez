# Notez Project Documentation

## Overview
Notez is a Django-based note-taking application that provides a RESTful API for managing notes. The project is structured to support easy extension and integration, using Django and Django REST Framework.

## Directory Structure
- **requirements.txt**: Lists Python dependencies.
- **mynotez/**: Main project folder.
  - **db.sqlite3**: SQLite database file (local development).
  - **manage.py**: Django management script.
  - **api/**: Contains the main API app.
    - **models.py**: Defines database models for notes.
    - **views.py**: Contains API views and endpoints.
    - **resources.py**: (If used) API resource definitions.
    - **admin.py**: Admin interface configuration.
    - **apps.py**: App configuration.
    - **tests.py**: Unit tests for the API.
    - **migrations/**: Database migration files.
  - **mynotez/**: Django project settings and configuration.
    - **settings.py**: Project settings.
    - **urls.py**: URL routing.
    - **asgi.py/wsgi.py**: ASGI/WSGI entry points.

## Setup
1. **Clone the repository**
2. **Create a virtual environment**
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
5. **Run the server**
   ```bash
   python mynotez/manage.py runserver
   ```

## API Usage
- The API is accessible at `http://localhost:8000/` by default.
- Use tools like Postman or curl to interact with the endpoints.

## Testing
Run tests with:
```bash
python mynotez/manage.py test
```

## Contribution
- Fork the repository
- Create a new branch for your feature or bugfix
- Submit a pull request

## License
Specify your license here.
