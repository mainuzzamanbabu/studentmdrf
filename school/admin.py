from django.contrib import admin
from .models import Student, Teacher, Subject, Classroom


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject_expertise', 'joined_date')
    search_fields = ('name', 'email')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'teacher')
    search_fields = ('name', 'code')
    list_filter = ('teacher',)


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name', 'grade', 'class_teacher')
    list_filter = ('grade',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'name', 'email', 'classroom', 'enrolled_date')
    search_fields = ('name', 'roll_number', 'email')
    list_filter = ('classroom', 'enrolled_date')
    filter_horizontal = ('subjects',)
