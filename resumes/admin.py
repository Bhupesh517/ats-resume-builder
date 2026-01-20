from django.contrib import admin
from .models import Resume, Skill, Education, Project, Experience

admin.site.register(Resume)
admin.site.register(Skill)
admin.site.register(Education)
admin.site.register(Project)
admin.site.register(Experience)
