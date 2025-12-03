# your_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
     
    path('', views.dashboard, name='dashboard'),
  

    

    # Academic Structure
    path('schemes/', views.scheme_list, name='scheme_list'),
    path('semester/<int:scheme_id>/', views.semester_list, name='semester_list'),
    path('subjects/<int:semester_id>/', views.subject_list, name='subject_list'),

    # Study Materials
    path('materials/<int:subject_id>/', views.material_list, name='material_list'),
    path('upload/<int:subject_id>/', views.upload_material, name='upload_material'),
    path('materials/delete/<int:pk>/', views.delete_material, name='delete_material'),

    # Downloads
    path('downloads/', views.downloads, name='downloads'),

    # Faculties
    path("faculties/", views.faculty_list, name="faculty_list"),

    # Projects
    path('projects/', views.project_titles, name='project_titles'),
    path('projects/upload/', views.upload_project, name='upload_project'),
    path('projects/delete/<int:pk>/', views.delete_project, name='delete_project'),
]
