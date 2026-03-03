from rest_framework import serializers
from ..models import Student, Teacher, Subject, Classroom


class TeacherSerializer(serializers.ModelSerializer):
    """Serializer for the Teacher model."""
    subject_count = serializers.SerializerMethodField()

    class Meta:
        model = Teacher
        fields = ['id', 'name', 'email', 'subject_expertise', 'phone', 'joined_date', 'subject_count']
        read_only_fields = ['joined_date']

    def get_subject_count(self, obj):
        return obj.subjects.count()


class SubjectSerializer(serializers.ModelSerializer):
    """Serializer for the Subject model."""
    teacher_name = serializers.CharField(source='teacher.name', read_only=True)

    class Meta:
        model = Subject
        fields = ['id', 'name', 'code', 'teacher', 'teacher_name', 'description']


class ClassroomSerializer(serializers.ModelSerializer):
    """Serializer for the Classroom model."""
    class_teacher_name = serializers.CharField(source='class_teacher.name', read_only=True)
    student_count = serializers.SerializerMethodField()

    class Meta:
        model = Classroom
        fields = ['id', 'name', 'grade', 'class_teacher', 'class_teacher_name', 'student_count']

    def get_student_count(self, obj):
        return obj.students.count()


class StudentSerializer(serializers.ModelSerializer):
    """Serializer for the Student model."""
    classroom_name = serializers.CharField(source='classroom.name', read_only=True)

    class Meta:
        model = Student
        fields = [
            'id', 'name', 'roll_number', 'email', 'date_of_birth',
            'classroom', 'classroom_name', 'subjects', 'enrolled_date'
        ]
        read_only_fields = ['enrolled_date']
