from django.shortcuts import render

# Create your views here.
def home(request):
    context = {'title': 'Home Page'}
    return render(request, 'main/home.html', context)

def about(request):
    context = {'title': 'About Page'}
    return render(request, 'main/about.html', context)

def resume(request):
    context = {'title': 'Resume Page'}
    return render(request, 'main/resume.html', context)