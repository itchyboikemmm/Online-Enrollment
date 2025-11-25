from django.db import models

class TestingDatabase(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}'

class Student(models.Model):
    student_id = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    student_address = models.CharField(max_length=100)
    student_dob = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.student_id} | {self.last_name}, {self.first_name}'

class Schedule(models.Model):
    schedule_id = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    day = models.CharField(max_length=100)
    start_time = models.CharField(max_length=100)
    end_time = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.schedule_id} | {self.subject} | {self.day} | {self.start_time} - {self.end_time}'

class Faculty(models.Model):
    faculty_id = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    department = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.faculty_id} | {self.position}: {self.first_name} {self.last_name} - {self.department}'

class Subject(models.Model):
    subject_id = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=100)
    subject_name = models.CharField(max_length=100)
    units = models.IntegerField()
    department = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.subject_code} - {self.subject_name} - {self.department}'

class Department(models.Model):
    department_id = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    department_code = models.CharField(max_length=100)
    department_head = models.CharField(max_length=100)
    year_founded = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.name} | {self.department_code} - {self.department_head}'