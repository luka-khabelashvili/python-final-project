from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('students/', views.students_list, name="students_list"),
    path('courses/', views.courses_list, name="courses_list"),
    path('grades/', views.grades_list, name="grades_list"),
]
