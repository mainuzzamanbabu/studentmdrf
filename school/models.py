from django.db import models


class Teacher(models.Model):
    """A teacher in the school."""
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    subject_expertise = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    joined_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Subject(models.Model):
    """A subject taught in the school."""
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subjects'
    )
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

    class Meta:
        ordering = ['code']


class Classroom(models.Model):
    """A classroom/section in the school."""
    name = models.CharField(max_length=50)
    grade = models.CharField(max_length=10)
    class_teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='classrooms'
    )

    def __str__(self):
        return f"{self.name} ({self.grade})"

    class Meta:
        ordering = ['grade', 'name']


class Student(models.Model):
    """A student enrolled in the school."""
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='students'
    )
    subjects = models.ManyToManyField(
        Subject,
        blank=True,
        related_name='students'
    )
    enrolled_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.roll_number} - {self.name}"

    class Meta:
        ordering = ['roll_number']
