from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Todo

def todo_list(request):
    # Clean up expired todos
    expired_todos = Todo.objects.filter(
        created_at__lt=timezone.now() - timezone.timedelta(minutes=1)
    )
    expired_todos.delete()
    
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Todo.objects.create(title=title)
        return redirect('todo_list')
    
    todos = Todo.objects.all()
    return render(request, 'todoapp/todo_list.html', {'todos': todos})

@csrf_exempt
def delete_todo(request, todo_id):
    if request.method == 'DELETE':
        try:
            todo = Todo.objects.get(id=todo_id)
            todo.delete()
            return JsonResponse({'success': True})
        except Todo.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Todo not found'})
    return JsonResponse({'success': False, 'error': 'Invalid method'})

def get_todos(request):
    # Clean up expired todos
    expired_todos = Todo.objects.filter(
        created_at__lt=timezone.now() - timezone.timedelta(minutes=1)
    )
    expired_todos.delete()
    
    todos = Todo.objects.all()
    todo_list = []
    for todo in todos:
        remaining_time = 60 - (timezone.now() - todo.created_at).total_seconds()
        todo_list.append({
            'id': todo.id,
            'title': todo.title,
            'created_at': todo.created_at.isoformat(),
            'remaining_time': max(0, remaining_time)
        })
    
    return JsonResponse({'todos': todo_list})