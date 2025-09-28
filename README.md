# CV Processor (Linear Algebra Demo)

A Django app that processes CVs and demonstrates linear algebra operations using Celery for async tasks.

---

## 🚀 Requirements
- Python 3.11+
- PostgreSQL 14+
- Redis (for Celery broker)

---

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/cvprocessor.git
   cd cvprocessor

2. **Create and activate a virtualenv**

    ```python -m venv venv
    source venv/bin/activate  # Linux / macOS
    venv\Scripts\activate     # Windows


3. **Install dependencies**
    ```
    pip install -r requirements.txt

---
## 🗄️ Database Setup (PostgreSQL)

1. **Create a PostgreSQL user and database**
    ```sql
    CREATE DATABASE cvprocessor_db;
    CREATE USER cvprocessor_user WITH PASSWORD 'cvprocessor_pass';
    ALTER ROLE cvprocessor_user SET client_encoding TO 'utf8';
    ALTER ROLE cvprocessor_user SET default_transaction_isolation TO 'read committed';
    ALTER ROLE cvprocessor_user SET timezone TO 'UTC';
    GRANT ALL PRIVILEGES ON DATABASE cvprocessor_db TO cvprocessor_user;

2. **Update environment variables in your shell or .env file:**
   ```bash
    export POSTGRES_DB=cvprocessor_db
    export POSTGRES_USER=cvprocessor_user
    export POSTGRES_PASSWORD=cvprocessor_pass
    export POSTGRES_HOST=localhost
    export POSTGRES_PORT=5432

3. **Run Migrations:**
   ```bash
    python manage.py migrate

4. **Create a Superuser**
   ```bash
    python manage.py createsuperuser```

---
## ▶️ Running the App

1. **Start Redis (broker for Celery)**
   ```bash
   redis-server 
    ```
2. **Start Django server**
    ```bash
   python manage.py runserver
    ```
3. **Start Celery worker**
    ```bash
   celery -A cvprocessor worker -l info
    ```

---
## 📦 Deployment Notes**
- Use Gunicorn as the WSGI server on AWS
   ```bash
   gunicorn cvprocessor.wsgi
- For static files in production, configure S3 with django-storages + boto3.

## 🏗️ Project Structure
```commandline
cvprocessor/
├── manage.py
├── config/       # settings, celery
├── apps/              # all apps (frontend, cvprocessing, linear_algebra, core)
├── media/             # uploads
└── logs/              # celery + django logs

```