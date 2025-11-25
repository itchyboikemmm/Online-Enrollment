from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.courses, name='courses'),
    path('pick_course/', views.pick_course, name='pick_course'),
]
