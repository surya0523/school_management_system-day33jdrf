from rest_framework.routers import DefaultRouter
from .views import (
    SchoolViewSet, TeacherViewSet, StudentViewSet, SubjectViewSet, 
    school_list_view, school_create_view, school_update_view, school_delete_view, 
    student_list_view
)
from django.urls import path, include

router = DefaultRouter()
router.register(r'schools', SchoolViewSet)
router.register(r'teachers', TeacherViewSet)
router.register(r'students', StudentViewSet)
router.register(r'subjects', SubjectViewSet)

urlpatterns = [
    # API URLs
    path('api/', include(router.urls)),

    # HTML URLs
    path('', school_list_view, name='school_list'),
    path('create/', school_create_view, name='school_create'),
    path('update/<int:pk>/', school_update_view, name='school_update'),
    path('delete/<int:pk>/', school_delete_view, name='school_delete'),
    
    path('students/', student_list_view, name='student_list'),
]