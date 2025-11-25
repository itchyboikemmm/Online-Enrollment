from django.urls import path
from . import views

urlpatterns = [
    path('registrations/', views.registrations, name='registrations'),
    path('stud_registrations/', views.stud_registrations, name='stud_registrations'),
]