from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import (
    Resume, Skill, Education, Project, Experience, Certification
)
from .forms import (
    ResumeForm, SkillForm, EducationForm,
    ProjectForm, ExperienceForm, CertificationForm
)


# =========================
# CREATE RESUME (PERSONAL DETAILS)
# =========================
from django.contrib.auth.decorators import login_required
from .models import Resume


def create_resume(request):
    # ✅ Always start fresh
    if 'resume_id' in request.session:
        from .models import Resume
        Resume.objects.filter(id=request.session['resume_id']).delete()
        del request.session['resume_id']

    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save()
            request.session['resume_id'] = resume.id
            return redirect('add_skills', resume_id=resume.id)
    else:
        form = ResumeForm()

    return render(request, 'create_resume.html', {
    'form': form,
    'active_step': 'personal'
})




# =========================
# ADD SKILLS
# =========================

def add_skills(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)

    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.resume = resume
            skill.save()
            return redirect('add_skills', resume_id=resume.id)
    else:
        form = SkillForm()

    skills = Skill.objects.filter(resume=resume)

    return render(request, 'add_skills.html', {
    'form': form,
    'skills': skills,
    'resume': resume,
    'active_step': 'skills'
})



# =========================
# ADD EDUCATION
# =========================

def add_education(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)

    if request.method == 'POST':
        form = EducationForm(request.POST)
        if form.is_valid():
            edu = form.save(commit=False)
            edu.resume = resume
            edu.save()
            return redirect('add_education', resume_id=resume.id)
    else:
        form = EducationForm()

    education_list = Education.objects.filter(resume=resume)

    return render(request, 'add_education.html', {
    'form': form,
    'education_list': education_list,
    'resume': resume,
    'active_step': 'education'
})

# =========================
# ADD PROJECTS
# ======================

def add_projects(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)

    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.resume = resume
            project.save()
            return redirect('add_projects', resume_id=resume.id)
    else:
        form = ProjectForm()

    projects = Project.objects.filter(resume=resume)

    return render(request, 'add_projects.html', {
    'form': form,
    'projects': projects,
    'resume': resume,
    'active_step': 'projects'
})

    


# =========================
# ADD EXPERIENCE
# =========================


def add_experience(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)

    if request.method == 'POST':
        form = ExperienceForm(request.POST)
        if form.is_valid():
            exp = form.save(commit=False)
            exp.resume = resume
            exp.save()
            return redirect('add_experience', resume_id=resume.id)
    else:
        form = ExperienceForm()

    experiences = Experience.objects.filter(resume=resume)

    return render(request, 'add_experience.html', {
    'form': form,
    'experiences': experiences,
    'resume': resume,
    'active_step': 'experience'
})





# certifications


def add_certifications(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    certifications = Certification.objects.filter(resume=resume)

    if request.method == 'POST':
        form = CertificationForm(request.POST)
        if form.is_valid():
            cert = form.save(commit=False)
            cert.resume = resume
            cert.save()
            return redirect('add_certifications', resume_id=resume.id)
    else:
        form = CertificationForm()

    return render(request, 'add_certifications.html', {
    'form': form,
    'certifications': certifications,
    'resume': resume,
    'active_step': 'certifications'
})


#resume_preview

def resume_preview(request, resume_id):
    # ✅ Allow only current session resume
    if request.session.get('resume_id') != resume_id:
        return redirect('create_resume')

    resume = get_object_or_404(Resume, id=resume_id)

    skills = Skill.objects.filter(resume=resume)
    education = Education.objects.filter(resume=resume)
    projects = Project.objects.filter(resume=resume)
    experiences = Experience.objects.filter(resume=resume)
    certifications = Certification.objects.filter(resume=resume)

    return render(request, 'resume_preview.html', {
        'resume': resume,
        'skills': skills,
        'education': education,
        'projects': projects,
        'experiences': experiences,
        'certifications': certifications,
        'active_step': 'preview'
    })



#PDF DOWNLOAD VIEW
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa


def download_resume_pdf(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)

    skills = Skill.objects.filter(resume=resume)
    education = Education.objects.filter(resume=resume)
    projects = Project.objects.filter(resume=resume)
    experiences = Experience.objects.filter(resume=resume)
    certifications = Certification.objects.filter(resume=resume)

    template = get_template('resume_pdf.html')
    html = template.render({
        'resume': resume,
        'skills': skills,
        'education': education,
        'projects': projects,
        'experiences': experiences,
        'certifications': certifications,
    })

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{resume.full_name}_ATS_Resume.pdf"'

    pisa.CreatePDF(html, dest=response)
    return response

