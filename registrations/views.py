from django.shortcuts import render
from django.http import HttpResponse

def registrations(request):
    return HttpResponse('Registrations:')

def stud_registrations(request):
    return HttpResponse('Registration as Student')