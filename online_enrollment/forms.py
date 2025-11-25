from django import forms
from .models import Student, Schedule, Faculty, Subject, Department

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_id', 'last_name', 'first_name', 'student_address', 'student_dob']

class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = ['schedule_id', 'subject', 'day', 'start_time', 'end_time']

class FacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = ['faculty_id', 'last_name', 'first_name', 'position', 'department']

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['subject_id', 'subject_code', 'subject_name', 'units', 'department']

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['department_id', 'name', 'department_code', 'department_head', 'year_founded']    