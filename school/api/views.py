from rest_framework import viewsets
from ..models import Student, Teacher, Subject, Classroom
from .serializers import (
    StudentSerializer, TeacherSerializer,
    SubjectSerializer, ClassroomSerializer,
)

class TeacherViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Teachers.
    GET /api/teachers/ | POST /api/teachers/
    GET /api/teachers/{id}/ | PUT | PATCH | DELETE
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Subjects.
    GET /api/subjects/ | POST /api/subjects/
    GET /api/subjects/{id}/ | PUT | PATCH | DELETE
    """
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer


class ClassroomViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Classrooms.
    GET /api/classrooms/ | POST /api/classrooms/
    GET /api/classrooms/{id}/ | PUT | PATCH | DELETE
    """
    queryset = Classroom.objects.all()
    serializer_class = ClassroomSerializer


class StudentViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Students.
    GET /api/students/ | POST /api/students/
    GET /api/students/{id}/ | PUT | PATCH | DELETE
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
