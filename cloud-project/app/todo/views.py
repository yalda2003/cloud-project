from django.shortcuts import render
from django.http import JsonResponse
from .models import Task
def index(request):
    tasks = list(Task.objects.values('id','title','done'))
    return JsonResponse({'tasks': tasks})