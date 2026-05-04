from django.contrib import admin
from .models import Student, Department, Course, Grade

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_no', 'name', 'email', 'department', 'year', 'cgpa', 'is_active']
    list_filter = ['department', 'year', 'gender', 'is_active']
    search_fields = ['name', 'roll_no', 'email']

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'hod']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'department', 'credits', 'semester']

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'grade', 'semester', 'year']
