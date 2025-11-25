from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.students, name='students'),
    path('greet_students/', views.greet_students, name='greet_students'),
]