from django import forms
from .models import Student, Teacher, Subject, Classroom


class TeacherForm(forms.ModelForm):
    """Form for creating and updating a Teacher."""
    class Meta:
        model = Teacher
        fields = ['name', 'email', 'subject_expertise', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter teacher name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'subject_expertise': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Mathematics'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
        }


class SubjectForm(forms.ModelForm):
    """Form for creating and updating a Subject."""
    class Meta:
        model = Subject
        fields = ['name', 'code', 'teacher', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter subject name'}),
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. MATH101'}),
            'teacher': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Brief description'}),
        }


class ClassroomForm(forms.ModelForm):
    """Form for creating and updating a Classroom."""
    class Meta:
        model = Classroom
        fields = ['name', 'grade', 'class_teacher']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Section A'}),
            'grade': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 10th'}),
            'class_teacher': forms.Select(attrs={'class': 'form-control'}),
        }


class StudentForm(forms.ModelForm):
    """Form for creating and updating a Student."""
    class Meta:
        model = Student
        fields = ['name', 'roll_number', 'email', 'date_of_birth', 'classroom', 'subjects']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter student name'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. S001'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'classroom': forms.Select(attrs={'class': 'form-control'}),
            'subjects': forms.SelectMultiple(attrs={'class': 'form-control', 'size': '5'}),
        }
