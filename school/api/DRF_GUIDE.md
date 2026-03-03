# Django REST Framework (DRF) Guide for School Management API

This guide explains the files inside the `school/api/` folder, how Django REST Framework (DRF) works in this project, and how you can add new features or models to the API.

## 1. The Structure of the `school/api/` Folder

The API logic is separated into three main files, following the standard DRF design pattern:

- **`serializers.py`**: Converts complex Django Models into JSON, and validates incoming JSON data to save into models. (Analogous to standard Django Forms).
- **`views.py`**: Handles the HTTP requests (GET, POST, PUT, DELETE) for the API endpoints. We use `ViewSets` which automatically handle standard CRUD operations. (Analogous to standard Django Views).
- **`urls.py`**: Maps the URL routes to the specific ViewSets. We use a `Router` to automatically generate URLs for all standard operations without writing them manually one by one.

---

## 2. Understanding `serializers.py`

Serializers are responsible for translating Django models to JSON (for API responses) and JSON to Django models (for API requests like POST/PUT).

### How it works:
```python
class StudentSerializer(serializers.ModelSerializer):
    # 1. Custom/Read-only fields
    classroom_name = serializers.CharField(source='classroom.name', read_only=True)

    class Meta:
        # 2. Specify the model
        model = Student
        
        # 3. Specify which fields to include in the JSON response/request
        fields = [
            'id', 'name', 'roll_number', 'email', 'date_of_birth',
            'classroom', 'classroom_name', 'subjects', 'enrolled_date'
        ]
        
        # 4. Prevent users from modifying certain fields via API (e.g., an auto-generated date)
        read_only_fields = ['enrolled_date']
```

**Key Concepts:**
- `ModelSerializer`: A shortcut that automatically creates a serializer based on a Django model's fields.
- `source='classroom.name'`: Allows you to traverse relationships and pull specific fields from related models (like a Foreign Key).
- `serializers.SerializerMethodField()`: Allows you to compute a value on the fly using a custom Python function (e.g., counting related items with `get_subject_count(self, obj)`).

---

## 3. Understanding `views.py` (ViewSets)

Instead of writing separate view functions for `list`, `create`, `retrieve`, `update`, and `destroy`, DRF provides **ViewSets** which bundle all this repetitive logic together.

### How it works:
```python
class StudentViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Students.
    """
    # 1. Provide the data (queryset) the ViewSet will use
    queryset = Student.objects.all()
    
    # 2. Specify how the data should be translated to/from JSON
    serializer_class = StudentSerializer
```

**What `ModelViewSet` automatically gives you:**
- `GET /api/students/` : List all students
- `POST /api/students/` : Create a new student
- `GET /api/students/{id}/` : Retrieve a specific student by ID
- `PUT /api/students/{id}/` : Update an entire student record
- `PATCH /api/students/{id}/` : Partially update a student record
- `DELETE /api/students/{id}/` : Delete a student record

---

## 4. Understanding `urls.py` (Routers)

Because a single `ViewSet` handles multiple URL patterns (listing vs single item), DRF provides a `DefaultRouter` to automatically generate all the necessary URL routes for us.

### How it works:
```python
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

# Registering a ViewSet with a specific URL prefix ('students')
router.register(r'students', views.StudentViewSet, basename='api-student')

# The router generates all the URLs and we assign them to `urlpatterns`
urlpatterns = router.urls
```

---

## 5. How to Add a New Model to the API

If you create a new model (e.g., an `Exam` model), here are the exact steps to expose it via the API so your frontend or external apps can use it:

### Step 1: Create the Serializer (`school/api/serializers.py`)
Import the new model and create a `ModelSerializer`.

```python
from ..models import Exam # (assuming the model is defined in school/models.py)

class ExamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = '__all__' # Include all fields, or explicitly list them: ['id', 'title', 'date']
```

### Step 2: Create the ViewSet (`school/api/views.py`)
Import the new model and the new serializer, then create a `ModelViewSet`.

```python
from ..models import Exam
from .serializers import ExamSerializer

class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all()
    serializer_class = ExamSerializer
```

### Step 3: Register the URL (`school/api/urls.py`)
Register the new ViewSet with the router.

```python
# Add this line below the existing router.register calls
router.register(r'exams', views.ExamViewSet, basename='api-exam')
```

That's it! Your new API endpoint will now be available at `http://127.0.0.1:8000/api/exams/` with full CRUD (Create, Read, Update, Delete) capabilities.

---

## 6. Advanced Customizations (For Later)

As you teach more advanced concepts, you can introduce these features:

### Overriding Default Methods
If you need custom logic when creating an object via the API, you can override the `perform_create` method in the ViewSet:

```python
class StudentViewSet(viewsets.ModelViewSet):
    # ...
    def perform_create(self, serializer):
        # Example: Automatically log who created the student
        print("A new student is being created!")
        serializer.save() # You can pass extra fields here like: serializer.save(created_by=self.request.user)
```

### Custom API Actions
If you need an endpoint that doesn't fit standard CRUD (e.g., an endpoint to mark a student as graduated), you use the `@action` decorator in `views.py`:

```python
from rest_framework.decorators import action
from rest_framework.response import Response

class StudentViewSet(viewsets.ModelViewSet):
    # ...
    
    @action(detail=True, methods=['post'])
    def graduate(self, request, pk=None):
        student = self.get_object()
        student.is_graduated = True
        student.save()
        return Response({'status': 'Student marked as graduated'})
```
This generates a new URL automatically: `POST /api/students/{id}/graduate/`
