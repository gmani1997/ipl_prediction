from django.shortcuts import render
from django.http import HttpResponse
from .models import Course

def apphome(request):
    return HttpResponse('This is the second app.')

def entered_app(request):
    return HttpResponse('Now you have entered into the app2.')


def course(request):
    all_courses = Course.objects.all()

    context = { 
        'courses': all_courses 
        }

    return render(request, 'course.html', context)
