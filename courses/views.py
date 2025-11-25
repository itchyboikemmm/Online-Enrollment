from django.shortcuts import render
from django.http import HttpResponse

def courses(request):
    return HttpResponse('Courses')

def pick_course(request):
    return HttpResponse('Pick your chosen course')