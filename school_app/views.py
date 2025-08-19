from rest_framework import viewsets
from .models import School, Teacher, Student, Subject
from .serializers import SchoolSerializer, TeacherSerializer, StudentSerializer, SubjectSerializer
from django.shortcuts import render, redirect
import requests

API_BASE_URL = 'http://127.0.0.1:8000/api/'

# ModelViewSets for API (Backend)
class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all().prefetch_related('students')
    serializer_class = SchoolSerializer

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all().prefetch_related('subjects')
    serializer_class = TeacherSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().select_related('school')
    serializer_class = StudentSerializer

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

# HTML Views (Frontend) - These will remain separate to handle the HTML pages
# and interact with the API using 'requests' library.

def school_list_view(request):
    try:
        response = requests.get(f"{API_BASE_URL}schools/")
        response.raise_for_status()
        schools_data = response.json()
    except requests.exceptions.RequestException as e:
        schools_data = []
        print(f"Error fetching data from API: {e}")
    return render(request, 'school_list.html', {'schools_data': schools_data})

def school_create_view(request):
    if request.method == 'POST':
        data = {
            'name': request.POST.get('name'),
            'address': request.POST.get('address')
        }
        try:
            response = requests.post(f"{API_BASE_URL}schools/", json=data)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error creating school: {e}")
        return redirect('school_list')
    return render(request, 'school_form.html')

def school_update_view(request, pk):
    school_data = {}
    try:
        response = requests.get(f"{API_BASE_URL}schools/{pk}/")
        response.raise_for_status()
        school_data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching school data: {e}")

    if request.method == 'POST':
        data = {
            'name': request.POST.get('name'),
            'address': request.POST.get('address')
        }
        try:
            response = requests.put(f"{API_BASE_URL}schools/{pk}/", json=data)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error updating school: {e}")
        return redirect('school_list')
    
    return render(request, 'school_form.html', {'school': school_data})

def school_delete_view(request, pk):
    try:
        response = requests.delete(f"{API_BASE_URL}schools/{pk}/")
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error deleting school: {e}")
    return redirect('school_list')

def student_list_view(request):
    try:
        response = requests.get(f"{API_BASE_URL}students/")
        response.raise_for_status()
        students_data = response.json()
    except requests.exceptions.RequestException as e:
        students_data = []
        print(f"Error fetching data from API: {e}")
    return render(request, 'student_list.html', {'students_data': students_data})