# Django Login Form with MySQL

A simple Django login form application connected to MySQL database.

## Prerequisites

1. Python 3.8 or higher
2. MySQL Server installed and running locally
3. MySQL database created (see setup steps below)

## Setup Instructions

### 1. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

**Note for Windows users:** If `mysqlclient` installation fails, you can use PyMySQL instead:

```bash
pip install PyMySQL
```

Then uncomment the lines in `mysite/__init__.py`:
```python
import pymysql
pymysql.install_as_MySQLdb()
```

### 2. MySQL Database Setup

1. Start your MySQL server
2. Login to MySQL:
   ```bash
   mysql -u root -p
   ```

3. Create the database:
   ```sql
   CREATE DATABASE django_login_db;
   ```

4. Exit MySQL:
   ```sql
   EXIT;
   ```

### 3. Configure Database Settings

Edit `mysite/mysite/settings.py` and update the database credentials if needed:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'django_login_db',  # Your database name
        'USER': 'root',              # Your MySQL username
        'PASSWORD': '',              # Your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 4. Run Migrations

Create the database tables:

```bash
cd mysite
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (Optional)

Create an admin user to test the login:

```bash
python manage.py createsuperuser
```

Follow the prompts to create your username and password.

### 6. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

1. Navigate to `http://127.0.0.1:8000/login/` to access the login page
2. Login with your superuser credentials (or any user account you've created)
3. After successful login, you'll be redirected to the home page
4. Click "Logout" to log out

## Project Structure

```
mysite/
├── authentication/          # Authentication app
│   ├── forms.py            # Login form
│   ├── views.py            # Login and home views
│   ├── urls.py             # URL routing
│   └── ...
├── mysite/                 # Project settings
│   ├── settings.py         # Django settings (including MySQL config)
│   ├── urls.py             # Main URL configuration
│   └── ...
├── templates/              # HTML templates
│   └── authentication/
│       ├── login.html      # Login page
│       └── home.html       # Home page
├── requirements.txt        # Python dependencies
└── manage.py              # Django management script
```

## Features

- Clean, modern login form UI
- MySQL database integration
- User authentication using Django's built-in auth system
- Success/error message display
- Responsive design
- CSRF protection

## Troubleshooting

### MySQL Connection Error

- Ensure MySQL server is running
- Verify database credentials in `settings.py`
- Check that the database exists

### ModuleNotFoundError: No module named 'MySQLdb'

- Install `mysqlclient`: `pip install mysqlclient`
- Or use PyMySQL (easier on Windows): `pip install PyMySQL` and uncomment the lines in `mysite/__init__.py`

### Database Migration Errors

- Make sure MySQL is running
- Verify database connection settings
- Try deleting migration files and running migrations again (development only)

