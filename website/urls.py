
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),

    path('edit/<int:student_id>/', views.edit_student, name='edit_student'),

    path('download-json/', views.download_json, name='download_json'),
]
