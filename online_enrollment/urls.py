from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_view, name='Students'),
    path('schedule/', views.schedule_view, name='Schedule'),
    path('faculty/', views.faculty_view, name='Faculty'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:pk>/', views.edit_student, name='edit_student'),
]