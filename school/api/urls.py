from rest_framework.routers import DefaultRouter
from . import views

# ============================================================
#  DRF API Router
# ============================================================
router = DefaultRouter()
router.register(r'students', views.StudentViewSet, basename='api-student')
router.register(r'teachers', views.TeacherViewSet, basename='api-teacher')
router.register(r'subjects', views.SubjectViewSet, basename='api-subject')
router.register(r'classrooms', views.ClassroomViewSet, basename='api-classroom')

urlpatterns = router.urls
