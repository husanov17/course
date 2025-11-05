from django.urls import path
from .views import (
    CourseListCreateAPIView, CourseDetailAPIView,
    InstructorListCreateView, InstructorDetailView
)

urlpatterns = [
    path('courses/', CourseListCreateAPIView.as_view()),
    path('courses/<int:id>/', CourseDetailAPIView.as_view()),

    path('instructors/', InstructorListCreateView.as_view()),
    path('instructors/<int:pk>/', InstructorDetailView.as_view()),
]
