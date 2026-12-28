
from django.urls import path
from . import views

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('students/', views.students, name='students'),
    path('add-student/', views.add_student, name='add_student'),
    path('courses/', views.courses, name='courses'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    # Student operations
    path(
        'delete/<int:student_id>/',
        views.delete_student,
        name='delete_student'
    ),

    path(
        'edit/<int:student_id>/',
        views.edit_student,
        name='edit_student'
    ),

    # JSON Download
    path(
        'download-json/',
        views.download_json,
        name='download_json'
    ),
]
