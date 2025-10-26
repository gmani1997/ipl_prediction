from django.shortcuts import render
from django.http import HttpResponse
from app2.models import Course



def home(request):
    return render(request, 'base.html', {'project':'Django'})

def second(request):
    return render(request, 'demo.html')

def third(request):
    return HttpResponse('This is the third page of the project.')


def course(request):
    all_courses = Course.objects.all()

    context = { 
        'courses': all_courses 
        }

    return render(request, 'course.html', context)
