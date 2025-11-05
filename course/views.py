from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics
from django.db.models import Q
from .models import Course, Instructor
from .serializers import CourseSerializer, InstructorSerializer
from .pagination import CustomPagination


class CourseListCreateAPIView(APIView):
    def get(self, request):
        search = request.GET.get('search', '')
        courses = Course.objects.filter(
            Q(title__icontains=search) | Q(description__icontains=search)
        ).order_by('-id')

        paginator = CustomPagination()
        paginated = paginator.paginate_queryset(courses, request)
        serializer = CourseSerializer(paginated, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class CourseDetailAPIView(APIView):
    def get_object(self, id):
        try:
            return Course.objects.get(id=id)
        except Course.DoesNotExist:
            return None

    def get(self, request, id):
        course = self.get_object(id)
        if not course:
            return Response({'error': 'Course not found'}, status=404)
        return Response(CourseSerializer(course).data)

    def put(self, request, id):
        course = self.get_object(id)
        if not course:
            return Response({'error': 'Course not found'}, status=404)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def patch(self, request, id):
        course = self.get_object(id)
        if not course:
            return Response({'error': 'Course not found'}, status=404)
        serializer = CourseSerializer(course, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, id):
        course = self.get_object(id)
        if not course:
            return Response({'error': 'Course not found'}, status=404)
        course.delete()
        return Response({'message': 'Deleted successfully'}, status=204)


class InstructorListCreateView(generics.ListCreateAPIView):
    queryset = Instructor.objects.all().order_by('-id')
    serializer_class = InstructorSerializer
    pagination_class = CustomPagination

    def get_queryset(self):
        search = self.request.GET.get('search', '')
        return Instructor.objects.filter(
            Q(full_name__icontains=search) | Q(specialization__icontains=search)
        ).order_by('-id')


class InstructorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer
