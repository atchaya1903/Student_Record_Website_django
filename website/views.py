
import json
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# HOME PAGE
def home(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()

    students = Student.objects.all()

    total_students = students.count()

    total_departments = students.values(
        'department'
    ).distinct().count()

    department_data = []

    for item in students.values('department').distinct():
        department_name = item['department']

        count = students.filter(
            department=department_name
        ).count()

        department_data.append({
            'department': department_name,
            'count': count
        })

    return render(request, 'website/index.html', {
        'form': form,
        'students': students,
        'total_students': total_students,
        'total_departments': total_departments,
        'department_data': department_data
    })


# STUDENTS PAGE
def students(request):
    student_list = Student.objects.all().order_by('id')

    return render(request, 'website/students.html', {
        'students': student_list
    })


# ADD STUDENT PAGE
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = StudentForm()

    return render(request, 'website/add_student.html', {
        'form': form
    })


# COURSES PAGE
def courses(request):
    department_choices = Student._meta.get_field(
        'department'
    ).choices

    return render(request, 'website/courses.html', {
        'departments': department_choices
    })


# ABOUT PAGE
def about(request):
    return render(request, 'website/about.html')


# CONTACT PAGE
def contact(request):
    return render(request, 'website/contact.html')


# DELETE STUDENT
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()

    return redirect('students')


# EDIT STUDENT
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('students')
    else:
        form = StudentForm(instance=student)

    return render(request, 'website/edit.html', {
        'form': form,
        'student': student
    })


# DOWNLOAD JSON
def download_json(request):
    students = Student.objects.all()

    student_data = list(students.values(
        'student_id',
        'name',
        'register_number',
        'email',
        'phone',
        'department',
        'address'
    ))

    response = HttpResponse(
        json.dumps(student_data, indent=4, ensure_ascii=False),
        content_type='application/json'
    )

    response['Content-Disposition'] = (
        'attachment; filename="student_records.json"'
    )

    return response
