from django.urls import path
from . import views, admin_views

app_name = 'authentication'

urlpatterns = [
    # Public website
    path('', views.home_view, name='home'),
    
    # Authentication URLs
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard (admin area)
    path('dashboard/', admin_views.dashboard_view, name='dashboard'),
    
    # Subject URLs
    path('subjects/', admin_views.subject_list, name='subject_list'),
    path('subjects/create/', admin_views.subject_create, name='subject_create'),
    path('subjects/<int:pk>/edit/', admin_views.subject_edit, name='subject_edit'),
    path('subjects/<int:pk>/delete/', admin_views.subject_delete, name='subject_delete'),
    
    # Teacher URLs
    path('teachers/', admin_views.teacher_list, name='teacher_list'),
    path('teachers/create/', admin_views.teacher_create, name='teacher_create'),
    path('teachers/<int:pk>/edit/', admin_views.teacher_edit, name='teacher_edit'),
    path('teachers/<int:pk>/delete/', admin_views.teacher_delete, name='teacher_delete'),
    
    # Student URLs
    path('students/', admin_views.student_list, name='student_list'),
    path('students/create/', admin_views.student_create, name='student_create'),
    path('students/<int:pk>/edit/', admin_views.student_edit, name='student_edit'),
    path('students/<int:pk>/delete/', admin_views.student_delete, name='student_delete'),
]

