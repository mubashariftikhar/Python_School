# Project Flow Diagram

## Visual Flow of Login Process

```
┌─────────────────────────────────────────────────────────────────┐
│                    USER VISITS WEBSITE                           │
│              http://localhost:8000/login/                        │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Django URL Router                             │
│                   (mysite/urls.py)                               │
│                                                                   │
│  path('', include('authentication.urls'))                        │
│  → Routes to authentication/urls.py                              │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              Authentication URL Router                           │
│              (authentication/urls.py)                            │
│                                                                   │
│  path('login/', views.login_view, name='login')                  │
│  → Matches! Calls login_view function                            │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Login View Function                           │
│                  (authentication/views.py)                       │
│                                                                   │
│  STEP 1: Check if already logged in                              │
│  ├─ YES → Redirect to home                                       │
│  └─ NO  → Continue                                               │
│                                                                   │
│  STEP 2: Check request type                                      │
│  ├─ GET  → Show empty login form                                 │
│  └─ POST → Process login (see below)                             │
└────────────────────────────┬────────────────────────────────────┘
                             │
                    ┌────────┴────────┐
                    │                 │
                    ▼                 ▼
        ┌──────────────────┐  ┌──────────────────┐
        │   GET Request    │  │   POST Request   │
        │  (First Visit)   │  │  (Form Submit)   │
        └────────┬─────────┘  └────────┬─────────┘
                 │                     │
                 ▼                     ▼
    ┌──────────────────────┐  ┌─────────────────────────────┐
    │ Create empty form    │  │ Extract form data           │
    │ LoginForm()          │  │ username = "john"           │
    │                      │  │ password = "secret123"      │
    └──────────┬───────────┘  └────────────┬────────────────┘
               │                           │
               │                           ▼
               │              ┌─────────────────────────────┐
               │              │ Validate form               │
               │              │ form.is_valid()             │
               │              └────────────┬────────────────┘
               │                           │
               │                           ▼
               │              ┌─────────────────────────────┐
               │              │ Query MySQL Database        │
               │              │ authenticate() function     │
               │              │                             │
               │              │ SELECT * FROM auth_user     │
               │              │ WHERE username='john'       │
               │              │ AND password_hash='...'     │
               │              └────────────┬────────────────┘
               │                           │
               │                  ┌────────┴────────┐
               │                  │                 │
               │                  ▼                 ▼
               │         ┌──────────────┐  ┌──────────────┐
               │         │ User Found   │  │ User NOT     │
               │         │ & Password   │  │ Found or     │
               │         │ Matches      │  │ Wrong Pass   │
               │         └──────┬───────┘  └──────┬───────┘
               │                │                  │
               │                │                  ▼
               │                │         ┌─────────────────┐
               │                │         │ Show Error Msg  │
               │                │         │ "Invalid login" │
               │                │         └────────┬────────┘
               │                │                  │
               │                ▼                  │
               │         ┌─────────────────┐      │
               │         │ Create Session  │      │
               │         │ login(request,  │      │
               │         │        user)    │      │
               │         └────────┬────────┘      │
               │                  │               │
               │                  ▼               │
               │         ┌─────────────────┐      │
               │         │ Redirect to     │      │
               │         │ Home Page (/)   │      │
               │         └────────┬────────┘      │
               │                  │               │
               └──────────────────┴───────────────┘
                                  │
                                  ▼
                    ┌─────────────────────────────┐
                    │   Render Template           │
                    │   (login.html or home.html) │
                    └─────────────┬───────────────┘
                                  │
                                  ▼
                    ┌─────────────────────────────┐
                    │   Send HTML to Browser      │
                    │   User sees the page        │
                    └─────────────────────────────┘
```

## File Organization

```
┌─────────────────────────────────────────────────────────────┐
│                    PROJECT STRUCTURE                         │
└─────────────────────────────────────────────────────────────┘

mysite/                          (Main Project)
│
├── mysite/                      (Project Settings)
│   ├── settings.py             ┌──────────────────────────────┐
│   │   ├── DATABASES          │ MySQL Connection Config       │
│   │   ├── INSTALLED_APPS     │ Lists all apps                │
│   │   └── LOGIN_URL          │ Where to redirect for login   │
│   │                          └──────────────────────────────┘
│   │
│   └── urls.py                ┌──────────────────────────────┐
│       └── Main Router        │ Entry point for all URLs     │
│                              │ Includes authentication URLs  │
│                              └──────────────────────────────┘
│
├── authentication/             (Login App)
│   ├── views.py               ┌──────────────────────────────┐
│   │   ├── home_view()        │ Shows welcome page           │
│   │   ├── login_view()       │ Handles login logic          │
│   │   └── logout_view()      │ Handles logout logic         │
│   │                          └──────────────────────────────┘
│   │
│   ├── forms.py               ┌──────────────────────────────┐
│   │   └── LoginForm          │ Defines form fields          │
│   │                          │ (username, password)         │
│   │                          └──────────────────────────────┘
│   │
│   ├── urls.py                ┌──────────────────────────────┐
│   │   ├── path('', ...)      │ Route for home page          │
│   │   ├── path('login/',...) │ Route for login page         │
│   │   └── path('logout/',..) │ Route for logout             │
│   │                          └──────────────────────────────┘
│   │
│   └── models.py              ┌──────────────────────────────┐
│                              │ Uses Django's built-in User  │
│                              │ model (no custom model)      │
│                              └──────────────────────────────┘
│
├── templates/                  (HTML Pages)
│   └── authentication/
│       ├── login.html         ┌──────────────────────────────┐
│       │                      │ Login form UI                │
│       │                      │ Displays username/password   │
│       │                      │ fields                       │
│       │                      └──────────────────────────────┘
│       │
│       └── home.html          ┌──────────────────────────────┐
│                              │ Welcome page after login     │
│                              │ Shows user info + logout btn │
│                              └──────────────────────────────┘
│
└── requirements.txt           ┌──────────────────────────────┐
                               │ Python packages needed       │
                               │ - Django                     │
                               │ - mysqlclient/PyMySQL        │
                               └──────────────────────────────┘
```

## Database Interaction

```
┌─────────────────────────────────────────────────────────────┐
│                    DATABASE LAYER                            │
└─────────────────────────────────────────────────────────────┘

Django View
    │
    │ authenticate(username='john', password='secret123')
    ▼
┌─────────────────────────────────────────────────────────────┐
│              Django ORM (Object-Relational Mapping)          │
│              (Translates Python to SQL)                      │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               │ Executes SQL Query:
                               │ SELECT * FROM auth_user
                               │ WHERE username='john'
                               │ AND password_hash='...'
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                    MySQL Database                            │
│                                                              │
│  ┌──────────────────────────────────────────┐              │
│  │         auth_user Table                  │              │
│  ├──────────────┬──────────────┬────────────┤              │
│  │ id │ username│ password_hash│ email      │              │
│  ├────┼─────────┼──────────────┼────────────┤              │
│  │ 1  │ john    │ pbkdf2_sha...│ john@...   │              │
│  │ 2  │ mary    │ pbkdf2_sha...│ mary@...   │              │
│  └────┴─────────┴──────────────┴────────────┘              │
│                                                              │
│  ┌──────────────────────────────────────────┐              │
│  │         auth_session Table               │              │
│  ├──────────────┬──────────────┬────────────┤              │
│  │ session_key  │ session_data │ expire_date│              │
│  └──────────────┴──────────────┴────────────┘              │
│         (Tracks who is logged in)                           │
└─────────────────────────────────────────────────────────────┘
```

## Request-Response Cycle

```
┌──────────────┐
│   Browser    │ 1. User types URL: http://localhost:8000/login/
└──────┬───────┘
       │ HTTP Request (GET)
       ▼
┌─────────────────────────────────────────────────────────────┐
│                    Django Server                             │
│                                                              │
│  2. URL Router matches pattern                               │
│  3. Calls login_view() function                              │
│  4. View creates LoginForm()                                 │
│  5. Renders login.html template                              │
│  6. Template generates HTML                                  │
└──────┬───────────────────────────────────────────────────────┘
       │ HTTP Response (HTML)
       ▼
┌──────────────┐
│   Browser    │ 7. Displays login form
└──────┬───────┘
       │ User fills form and clicks "Login"
       │ HTTP Request (POST) with username & password
       ▼
┌─────────────────────────────────────────────────────────────┐
│                    Django Server                             │
│                                                              │
│  8. URL Router matches pattern                               │
│  9. Calls login_view() function                              │
│ 10. View extracts username & password from POST data         │
│ 11. Queries MySQL database                                   │
│ 12. If valid: Creates session & redirects                    │
│ 13. If invalid: Renders login.html with error                │
└──────┬───────────────────────────────────────────────────────┘
       │ HTTP Response (Redirect or HTML)
       ▼
┌──────────────┐
│   Browser    │ 14. Shows home page (if logged in) or error
└──────────────┘
```

## Key Files and Their Roles

| File | Role | What It Does |
|------|------|--------------|
| `mysite/urls.py` | Main Router | First place URLs are checked. Routes requests to apps. |
| `authentication/urls.py` | App Router | Routes for login app. Maps URLs to view functions. |
| `authentication/views.py` | Business Logic | Processes login, checks database, creates sessions. |
| `authentication/forms.py` | Form Definition | Defines login form structure and validation. |
| `templates/authentication/login.html` | UI | What user sees - the actual login form. |
| `mysite/settings.py` | Configuration | Database connection, app settings, security. |

