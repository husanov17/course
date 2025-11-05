from django.contrib import admin
from .models import Course, Instructor


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'price', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'description')


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'specialization', 'joined_date')
    list_filter = ('specialization', 'joined_date')
    search_fields = ('full_name', 'specialization', 'email')
