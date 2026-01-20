from django import forms
from .models import Resume, Skill, Education, Project, Experience


# =========================
# RESUME (PERSONAL DETAILS)
# =========================
class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        exclude = ['user']
        widgets = {
            'summary': forms.Textarea(attrs={'rows': 4}),
        }


# =========================
# SKILL FORM
# =========================
class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['category', 'name']


# =========================
# EDUCATION FORM
# =========================
class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = ['level', 'institution', 'degree', 'branch', 'year', 'score']


# =========================
# PROJECT FORM
# =========================
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'title',
            'project_type',
            'duration',
            'description',
            'technologies',
            'github_link',
            'live_link',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


# =========================
# EXPERIENCE FORM
# =========================
class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = [
            'exp_type',
            'role',
            'company',
            'duration',
            'description',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

#certifications
from .models import Certification

class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        fields = ['name', 'issuer', 'year']


