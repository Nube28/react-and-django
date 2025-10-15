from django.http import HttpResponse, JsonResponse
from .models import Project, Task
from django.shortcuts import get_object_or_404, render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def hello(request, username):
    return HttpResponse("<h1> Hello %s </h1>" %username)

def about(request):
    return render(request, 'about.html')

def projects(request):
    #projects = list(Project.objects.values())
    #return JsonResponse(projects, safe=False)
    return render(request, 'projects.html')

def tasks(request, id):
    #task = get_object_or_404(Task, id=id)
    #return HttpResponse("task: %s" % task.title)
    return render(request, 'task.html')