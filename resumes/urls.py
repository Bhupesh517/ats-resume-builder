from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_resume, name='create_resume'),

    path('skills/<int:resume_id>/', views.add_skills, name='add_skills'),
    path('education/<int:resume_id>/', views.add_education, name='add_education'),
    path('projects/<int:resume_id>/', views.add_projects, name='add_projects'),
    path('experience/<int:resume_id>/', views.add_experience, name='add_experience'),
    path('certifications/<int:resume_id>/', views.add_certifications, name='add_certifications'),
    path('preview/<int:resume_id>/', views.resume_preview, name='resume_preview'),
    path('download/<int:resume_id>/', views.download_resume_pdf, name='download_resume_pdf'),
]