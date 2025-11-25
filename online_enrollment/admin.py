from django.contrib import admin
from .models import TestingDatabase, Student, Schedule, Faculty, Subject, Department

admin.site.register(TestingDatabase)
admin.site.register(Student)
admin.site.register(Schedule)
admin.site.register(Faculty)
admin.site.register(Subject)
admin.site.register(Department)