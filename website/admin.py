from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'student_id',
        'name',
        'register_number',
        'email',
        'phone',
        'department'
    )

    search_fields = ('student_id', 'name', 'register_number')
    list_filter = ('department',)
