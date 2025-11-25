from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student, Schedule, Faculty, Subject, Department

def student_view(request):
    students = Student.objects.all().values()

    return render(request, 'student.html', {"students": students})

def schedule_view(request):
    schedule = Schedule.objects.all().values()

    return render(request, 'schedule.html', {"schedules": schedule})

def faculty_view(request):
    faculty = Faculty.objects.all().values()

    return render(request, 'faculty.html', {"faculties": faculty})

def subject_view(request):
    subject = Subject.objects.all().values()

    return render(request, 'faculty.html', {"Subjects": subject})

def department_view(request):
    department = Department.objects.all().values()

    return render(request, 'department.html', {"Deparment": department})

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('Students')

    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})

def edit_student(request):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('Students')

    else:
        form = StudentForm(instance=student)
    return render(request, 'add_student.html', {'form': form})