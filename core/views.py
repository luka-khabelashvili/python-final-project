from django.shortcuts import render
from .models import Student, Course, Grade

def home(request):
    return render(request, "core/home.html")

def students_list(request):
    students = Student.objects.all()
    return render(request, "core/students_list.html", {"students": students})

def courses_list(request):
    courses = Course.objects.all()
    return render(request, "core/courses_list.html", {"courses": courses})

def grades_list(request):
    grades = Grade.objects.all()
    return render(request, "core/grades_list.html", {"grades": grades})
