from django.contrib import admin
from .models import Student, Course, Grade

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "enrollment_date")

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "name")

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "score")
