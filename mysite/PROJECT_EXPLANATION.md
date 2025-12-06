# Django Login Project - Simple Explanation

## What is This Project?

This is a **Django web application** that allows users to log in using a username and password. The login information is stored in a **MySQL database**. Think of it like a simple login system for a website.

---

## Project Structure

```
mysite/
├── authentication/          # Our login app (like a module)
│   ├── views.py            # The brain - handles user requests
│   ├── forms.py            # Defines the login form structure
│   ├── urls.py             # Routes for this app
│   └── models.py           # Database models (uses Django's built-in User)
│
├── mysite/                 # Main project settings
│   ├── settings.py         # Configuration (database, apps, etc.)
│   └── urls.py             # Main routing file
│
└── templates/              # HTML pages
    └── authentication/
        ├── login.html      # Login page
        └── home.html       # Welcome page after login
```

---

## How It Works - Step by Step

### 1. **Request Flow** (What happens when you visit the website)

```
User Types URL → Django URL Router → View Function → Template → HTML Response
     ↓                ↓                  ↓             ↓            ↓
http://...      urls.py            views.py      HTML files    Browser shows page
```

### 2. **The Routes (URL Routing)**

Routes are like **addresses** that tell Django what page to show when someone visits a URL.

#### Main Routes File (`mysite/urls.py`)
```python
urlpatterns = [
    path('admin/', admin.site.urls),              # Admin panel at /admin/
    path('', include('authentication.urls')),     # All other URLs handled by authentication app
]
```

#### Authentication Routes (`authentication/urls.py`)
```python
urlpatterns = [
    path('', views.home_view, name='home'),       # http://localhost:8000/ → Home page
    path('login/', views.login_view, name='login'),   # http://localhost:8000/login/ → Login page
    path('logout/', views.logout_view, name='logout'), # http://localhost:8000/logout/ → Logout
]
```

**Simple Translation:**
- `/` → Shows home page (requires login)
- `/login/` → Shows login form
- `/logout/` → Logs user out and redirects to login

---

## Backend Logic - The View Functions

### **1. Home View** (`home_view`)
```python
def home_view(request):
    return render(request, 'authentication/home.html', {'user': request.user})
```
**What it does:**
- Shows the welcome page
- Passes the logged-in user's information to the template
- Anyone can access (Django checks if user is logged in automatically)

### **2. Login View** (`login_view`) - THE MAIN LOGIC
```python
def login_view(request):
    # If already logged in, go to home
    if request.user.is_authenticated:
        return redirect('authentication:home')
    
    # If user submits the form (POST request)
    if request.method == 'POST':
        form = LoginForm(request.POST)  # Get form data
        if form.is_valid():
            username = form.cleaned_data['username']  # Get username
            password = form.cleaned_data['password']  # Get password
            
            # Check if username/password exist in database
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)  # Start a session (user is now logged in)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('/')  # Go to home page
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()  # Show empty form
    
    return render(request, 'authentication/login.html', {'form': form})
```

**What it does step by step:**
1. **GET Request** (first visit): Shows empty login form
2. **POST Request** (after clicking login):
   - Gets username and password from form
   - **Queries MySQL database** to check if user exists
   - If valid: Creates a session (user is logged in) → Redirects to home
   - If invalid: Shows error message → Shows form again

### **3. Logout View** (`logout_view`)
```python
@login_required  # Only works if user is logged in
def logout_view(request):
    logout(request)  # End the session
    messages.success(request, 'You have been logged out successfully.')
    return redirect('authentication:login')  # Go to login page
```

**What it does:**
- Ends the user's session (they're logged out)
- Shows success message
- Redirects to login page

---

## The Form (`forms.py`)

```python
class LoginForm(forms.Form):
    username = forms.CharField(...)  # Username input field
    password = forms.CharField(...)  # Password input field (hidden)
```

**What it does:**
- Defines what fields the login form has
- Adds validation (checks if fields are filled)
- Adds styling classes for the HTML

---

## Database Model

**Important:** This project uses Django's **built-in User model** - no custom model needed!

Django automatically creates these tables in MySQL:
- `auth_user` - Stores usernames, passwords (hashed), emails, etc.
- `auth_session` - Tracks who is logged in

**When you run `python manage.py migrate`, Django creates:**
- Tables for users
- Tables for sessions
- Tables for permissions
- All managed by Django automatically

**To create a user, run:**
```bash
python manage.py createsuperuser
```

This stores the user in the MySQL `auth_user` table.

---

## Database Connection (`settings.py`)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',  # Use MySQL
        'NAME': 'django_login_db',              # Database name
        'USER': 'root',                         # MySQL username
        'PASSWORD': '',                         # MySQL password
        'HOST': 'localhost',                    # Where MySQL is running
        'PORT': '3306',                         # MySQL port
    }
}
```

**What it does:**
- Tells Django to connect to MySQL instead of SQLite
- All user data is stored in MySQL database
- When you login, Django queries this database

---

## Complete Request Flow Example

### Scenario: User wants to log in

1. **User visits:** `http://localhost:8000/login/`
   - Django checks `urls.py` → Finds `path('login/', views.login_view)`
   - Calls `login_view` function

2. **GET Request** (first time):
   - `login_view` creates empty `LoginForm()`
   - Renders `login.html` template with the form
   - User sees login page

3. **User enters username/password and clicks "Login"**:
   - Browser sends **POST request** with form data
   - `login_view` receives POST request

4. **Backend Processing:**
   ```
   Extract username & password
   ↓
   Query MySQL database (auth_user table)
   ↓
   Check if password matches (Django hashes passwords automatically)
   ↓
   If match → Create session → Redirect to home
   If no match → Show error → Show form again
   ```

5. **If login successful:**
   - Django creates a **session** (cookie stored in browser)
   - User redirected to `/` (home page)
   - Home page shows: "Welcome! You are logged in as [username]"

6. **If login fails:**
   - Error message shown
   - User stays on login page
   - Can try again

---

## Key Concepts in Simple Words

1. **View Functions** = The "brain" - they process requests and return responses
2. **URLs/Routes** = The "addresses" - they map URLs to view functions
3. **Forms** = The "input structure" - defines what fields users can fill
4. **Templates** = The "HTML pages" - what users actually see
5. **Models** = The "database tables" - stores data (we use Django's built-in User model)
6. **Database** = MySQL - stores all user information securely
7. **Session** = Keeps track of who is logged in (stored as a cookie)

---

## Security Features

1. **Password Hashing**: Passwords are never stored in plain text
2. **CSRF Protection**: Prevents form hijacking attacks
3. **Session Management**: Secure way to track logged-in users
4. **Authentication**: Django checks credentials before allowing access

---

## Summary

**In one sentence:**
When a user visits `/login/`, Django shows a form. When submitted, Django checks the MySQL database for matching username/password. If found, it creates a session and redirects to home. If not, it shows an error.

**The flow:**
```
URL → Router → View → Database Check → Session Creation → Redirect
```

This is how every login system works - this is just a Django implementation!

