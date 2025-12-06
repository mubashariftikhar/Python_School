from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Student, Teacher, Subject
from .forms import StudentForm, TeacherForm, SubjectForm


@login_required
def dashboard_view(request):
    """Main admin dashboard"""
    students_count = Student.objects.count()
    teachers_count = Teacher.objects.count()
    subjects_count = Subject.objects.count()
    
    context = {
        'students_count': students_count,
        'teachers_count': teachers_count,
        'subjects_count': subjects_count,
        'recent_students': Student.objects.all()[:5],
        'recent_teachers': Teacher.objects.all()[:5],
    }
    return render(request, 'authentication/dashboard.html', context)


# ==================== SUBJECT MANAGEMENT ====================

@login_required
def subject_list(request):
    """List all subjects"""
    subjects = Subject.objects.all()
    return render(request, 'authentication/subject_list.html', {'subjects': subjects})


@login_required
def subject_create(request):
    """Create new subject"""
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject created successfully!')
            return redirect('authentication:subject_list')
    else:
        form = SubjectForm()
    return render(request, 'authentication/subject_form.html', {'form': form, 'title': 'Create Subject'})


@login_required
def subject_edit(request, pk):
    """Edit existing subject"""
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject updated successfully!')
            return redirect('authentication:subject_list')
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'authentication/subject_form.html', {'form': form, 'subject': subject, 'title': 'Edit Subject'})


@login_required
def subject_delete(request, pk):
    """Delete subject"""
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        subject.delete()
        messages.success(request, 'Subject deleted successfully!')
        return redirect('authentication:subject_list')
    return render(request, 'authentication/subject_confirm_delete.html', {'subject': subject})


# ==================== TEACHER MANAGEMENT ====================

@login_required
def teacher_list(request):
    """List all teachers"""
    teachers = Teacher.objects.all()
    return render(request, 'authentication/teacher_list.html', {'teachers': teachers})


@login_required
def teacher_create(request):
    """Create new teacher"""
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data.get('password')
            first_name = form.cleaned_data.get('first_name', '')
            last_name = form.cleaned_data.get('last_name', '')
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
                return render(request, 'authentication/teacher_form.html', {'form': form, 'title': 'Create Teacher'})
            
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password or 'defaultpass123',
                first_name=first_name,
                last_name=last_name
            )
            
            teacher = form.save(commit=False)
            teacher.user = user
            teacher.save()
            form.save_m2m()  # Save many-to-many relationships
            
            messages.success(request, 'Teacher created successfully!')
            return redirect('authentication:teacher_list')
    else:
        form = TeacherForm()
    return render(request, 'authentication/teacher_form.html', {'form': form, 'title': 'Create Teacher'})


@login_required
def teacher_edit(request, pk):
    """Edit existing teacher"""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data.get('password')
            first_name = form.cleaned_data.get('first_name', '')
            last_name = form.cleaned_data.get('last_name', '')
            
            user = teacher.user
            if username != user.username and User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
                return render(request, 'authentication/teacher_form.html', {'form': form, 'teacher': teacher, 'title': 'Edit Teacher'})
            
            user.username = username
            user.email = email
            user.first_name = first_name
            user.last_name = last_name
            if password:
                user.set_password(password)
            user.save()
            
            teacher = form.save(commit=False)
            teacher.user = user
            teacher.save()
            form.save_m2m()
            
            messages.success(request, 'Teacher updated successfully!')
            return redirect('authentication:teacher_list')
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'authentication/teacher_form.html', {'form': form, 'teacher': teacher, 'title': 'Edit Teacher'})


@login_required
def teacher_delete(request, pk):
    """Delete teacher"""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.user.delete()  # This also deletes the teacher due to CASCADE
        messages.success(request, 'Teacher deleted successfully!')
        return redirect('authentication:teacher_list')
    return render(request, 'authentication/teacher_confirm_delete.html', {'teacher': teacher})


# ==================== STUDENT MANAGEMENT ====================

@login_required
def student_list(request):
    """List all students"""
    students = Student.objects.all()
    return render(request, 'authentication/student_list.html', {'students': students})


@login_required
def student_create(request):
    """Create new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data.get('password')
            first_name = form.cleaned_data.get('first_name', '')
            last_name = form.cleaned_data.get('last_name', '')
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
                return render(request, 'authentication/student_form.html', {'form': form, 'title': 'Create Student'})
            
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password or 'defaultpass123',
                first_name=first_name,
                last_name=last_name
            )
            
            student = form.save(commit=False)
            student.user = user
            student.save()
            form.save_m2m()
            
            messages.success(request, 'Student created successfully!')
            return redirect('authentication:student_list')
    else:
        form = StudentForm()
    return render(request, 'authentication/student_form.html', {'form': form, 'title': 'Create Student'})


@login_required
def student_edit(request, pk):
    """Edit existing student"""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data.get('password')
            first_name = form.cleaned_data.get('first_name', '')
            last_name = form.cleaned_data.get('last_name', '')
            
            user = student.user
            if username != user.username and User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
                return render(request, 'authentication/student_form.html', {'form': form, 'student': student, 'title': 'Edit Student'})
            
            user.username = username
            user.email = email
            user.first_name = first_name
            user.last_name = last_name
            if password:
                user.set_password(password)
            user.save()
            
            student = form.save(commit=False)
            student.user = user
            student.save()
            form.save_m2m()
            
            messages.success(request, 'Student updated successfully!')
            return redirect('authentication:student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'authentication/student_form.html', {'form': form, 'student': student, 'title': 'Edit Student'})


@login_required
def student_delete(request, pk):
    """Delete student"""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.user.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('authentication:student_list')
    return render(request, 'authentication/student_confirm_delete.html', {'student': student})

