from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
# from django.http import HttpResponse
# Create your views here.
# accepts a request object, and return a http response
def home(request):
    # return HttpResponse("Todo project is live.") -> this is for plain text

    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
        return redirect('home')
    
    tasks = Task.objects.all()
    return render(request, 'todo/home.html', {'tasks': tasks})



    # tasks = Task.objects.all() #That is ORM querying. It fetches all rows from the Task table.
    # return render(request, 'todo/home.html', {"tasks": tasks})


def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id) # Fetch object or show 404 error if it doesn’t exist.
    task.completed = not task.completed
    task.save() # update database
    return redirect('home')

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('home')

