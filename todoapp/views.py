from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

from todoapp.models import TodoListItem

def loadDateToFile():
    active = TodoListItem.objects.all()
    file = open("tasks.txt", "w", encoding="UTF-8")
    for task in active:
        file.write(task.content + "\n")
    file.close()

def loadDateFromFile():
#    if TodoListItem.objects.exists():
#        return
    with open("tasks.txt", "r", encoding="UTF-8") as f:
        for line in f:
            content = line.strip()
            if content:
                TodoListItem.objects.create(content = content)

def loadFromFile(request):
    return HttpResponseRedirect("/todoapp/")
    loadDateToFile()

def home(request):
    return render(request, "home.html")

# Create your views here.
def todoappview(request):
    # loadDateFromFile()
    all_todo_items = TodoListItem.objects.all()
    return render(request, 'todolist.html', {'all_items': all_todo_items})



def addTodoView(request):
    x = request.POST['content']
    new_item = TodoListItem(content = x)
    new_item.save()
    loadDateToFile()
    return HttpResponseRedirect('/todoapp/')

def deleteTodoView(request, i):
    y = TodoListItem.objects.get(id=i)
    y.delete()
    # new_item = TodoListItem(content = x)
    # new_item.save()
    loadDateToFile()
    return HttpResponseRedirect('/todoapp/')

