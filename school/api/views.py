from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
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
    3. ModelViewSet = Full CRUD in 3 lines (the power move!)
    API endpoint for Students.
    GET /api/students/ | POST /api/students/
    GET /api/students/{id}/ | PUT | PATCH | DELETE
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


# =============================================================================
#  ALTERNATIVE IMPLEMENTATIONS (Commented out for reference)
# =============================================================================

"""
# 1. @api_view = Simple function decorator (like Django views)
@api_view(['GET', 'POST'])
def student_list_create_view(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)
        
    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def student_detail_view(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# 2. APIView = Class-based (separate methods per HTTP verb)
class StudentListCreateAPIView(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StudentDetailAPIView(APIView):
    def get_object(self, pk):
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return None

    def get(self, request, pk):
        student = self.get_object(pk)
        if student is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    def put(self, request, pk):
        student = self.get_object(pk)
        if student is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        student = self.get_object(pk)
        if student is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""
