"""school_project URL Configuration

URL Structure:
  /                → Dashboard (home page)
  /students/       → Student CRUD (Django templates)
  /teachers/       → Teacher CRUD (Django templates)
  /subjects/       → Subject CRUD (Django templates)
  /classrooms/     → Classroom CRUD (Django templates)
  /admin/          → Django Admin
  /api/            → DRF REST API (JSON endpoints)
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('school.api.urls')),      # DRF API endpoints
    path('', include('school.urls')),             # Django template CRUD
]
