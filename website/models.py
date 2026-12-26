
from django.db import models


class Student(models.Model):

    DEPARTMENT_CHOICES = [
        ('CSE', 'Computer Science and Engineering'),
        ('IT', 'Information Technology'),
        ('ECE', 'Electronics and Communication Engineering'),
        ('EEE', 'Electrical and Electronics Engineering'),
        ('MECH', 'Mechanical Engineering'),
        ('CIVIL', 'Civil Engineering'),
        ('AI & DS', 'Artificial Intelligence and Data Science'),
    ]

    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    register_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    department = models.CharField(
        max_length=100,
        choices=DEPARTMENT_CHOICES
    )

    address = models.TextField()

    def __str__(self):
        return self.name
