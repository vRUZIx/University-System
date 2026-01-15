from django.contrib import admin
from .models import Department, Course, Student


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')
    ordering = ('name',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'department', 'credits', 'created_at')
    list_filter = ('department', 'created_at')
    search_fields = ('title', 'department__code')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'get_course_count')
    search_fields = ('first_name', 'last_name')
    filter_horizontal = ('courses',)
    def get_course_count(self, obj):
        return obj.courses.count()
    get_course_count.short_description = 'Courses Enrolled'













