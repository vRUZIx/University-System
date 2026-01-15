from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Course, Student


def home(request):
    context = {
        'uni_name': 'EduCore University',
        'current_date': timezone.now()
    }
    return render(request, 'home.html', context)



def course_list(request):
    courses = Course.objects.select_related('department').all()
    context = {
        'courses': courses
    }
    return render(request, 'academics/course_list.html', context)

def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    students = course.students.all()
    context = {
        'course': course,
        'students': students
    }
    return render(request, 'academics/course_detail.html', context)


def student_list(request):
    students = Student.objects.prefetch_related('courses').all()
    context = {
        'students': students
    }
    return render(request, 'academics/student_list.html', context)
    
