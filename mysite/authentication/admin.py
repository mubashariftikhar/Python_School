from django.contrib import admin
from .models import Student, Teacher, Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'created_at']
    search_fields = ['name', 'code']
    list_filter = ['created_at']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'user', 'phone', 'get_subjects']
    search_fields = ['employee_id', 'user__username', 'user__email']
    list_filter = ['created_at']
    filter_horizontal = ['subjects']

    def get_subjects(self, obj):
        return ", ".join([s.name for s in obj.subjects.all()])
    get_subjects.short_description = 'Subjects'


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'user', 'gender', 'phone', 'get_subjects']
    search_fields = ['student_id', 'user__username', 'user__email']
    list_filter = ['gender', 'created_at']
    filter_horizontal = ['subjects']

    def get_subjects(self, obj):
        return ", ".join([s.name for s in obj.subjects.all()])
    get_subjects.short_description = 'Subjects'

