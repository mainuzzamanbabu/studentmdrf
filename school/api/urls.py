from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# ============================================================
#  DRF API Router (For ModelViewSet)
# ============================================================
router = DefaultRouter()
router.register(r'students', views.StudentViewSet, basename='api-student')
router.register(r'teachers', views.TeacherViewSet, basename='api-teacher')
router.register(r'subjects', views.SubjectViewSet, basename='api-subject')
router.register(r'classrooms', views.ClassroomViewSet, basename='api-classroom')

urlpatterns = [
    # Router URLs include all CRUD endpoints for all registered viewsets
    path('', include(router.urls)),
]

"""
# =============================================================================
#  ALTERNATIVE URL CONFIGURATIONS (Commented out for reference)
# =============================================================================

# 1. URL patterns for @api_view (Function-based)
# Requires manual mapping of each URL to a function
# urlpatterns += [
#     path('students-fbv/', views.student_list_create_view, name='student-list-fbv'),
#     path('students-fbv/<int:pk>/', views.student_detail_view, name='student-detail-fbv'),
# ]

# 2. URL patterns for APIView (Class-based)
# Requires manual mapping, using .as_view() for class-based views
# urlpatterns += [
#     path('students-cbv/', views.StudentListCreateAPIView.as_view(), name='student-list-cbv'),
#     path('students-cbv/<int:pk>/', views.StudentDetailAPIView.as_view(), name='student-detail-cbv'),
# ]
"""
