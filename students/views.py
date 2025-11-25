from django.shortcuts import render
from django.http import HttpResponse

def students(request):
    return HttpResponse('Students:')

def greet_students(request):
    return HttpResponse('Welcome to DLL!')