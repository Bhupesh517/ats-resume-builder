from django.db import models
from django.contrib.auth.models import User

# =========================
# RESUME (PERSONAL DETAILS)
# =========================
from django.contrib.auth.models import User

class Resume(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    location = models.CharField(max_length=100)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    summary = models.TextField()


    def __str__(self):
        return self.full_name


# =========================
# SKILLS
# =========================
class Skill(models.Model):
    SKILL_CATEGORIES = [
        ('Programming Languages', 'Programming Languages'),
        ('Web Technologies', 'Web Technologies'),
        ('Frameworks & Libraries', 'Frameworks & Libraries'),
        ('Concepts', 'Concepts'),
        ('Databases', 'Databases'),
        ('Tools & Platforms', 'Tools & Platforms'),
    ]

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    category = models.CharField(max_length=50, choices=SKILL_CATEGORIES)
    name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.category} - {self.name}"


# =========================
# EDUCATION
# =========================
class Education(models.Model):
    EDUCATION_LEVELS = [
        ('10th', '10th'),
        ('Intermediate', 'Intermediate / Diploma'),
        ('Graduation', 'Graduation'),
        ('Post Graduation', 'Post Graduation'),
    ]

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    level = models.CharField(max_length=20, choices=EDUCATION_LEVELS)
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=100, blank=True)
    branch = models.CharField(max_length=100, blank=True)
    year = models.CharField(max_length=20)
    score = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.level} - {self.institution}"


# =========================
# PROJECTS
# =========================
class Project(models.Model):
    PROJECT_TYPES = [
        ('Academic', 'Academic'),
        ('Personal', 'Personal'),
        ('Internship', 'Internship'),
    ]

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPES)
    duration = models.CharField(max_length=50)
    description = models.TextField()
    technologies = models.CharField(max_length=200)
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)

    def __str__(self):
        return self.title


# =========================
# EXPERIENCE / INTERNSHIP
# =========================
class Experience(models.Model):
    EXPERIENCE_TYPES = [
        ('Internship', 'Internship'),
        ('Full-Time', 'Full-Time'),
    ]

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    exp_type = models.CharField(max_length=20, choices=EXPERIENCE_TYPES)
    role = models.CharField(max_length=100)
    company = models.CharField(max_length=150)
    duration = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return f"{self.role} - {self.company}"
    
    # certifications

class Certification(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=150, blank=True)
    year = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return self.name
