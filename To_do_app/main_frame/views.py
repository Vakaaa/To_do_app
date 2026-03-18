from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from login.models import Task

@login_required
def tasks_for_user(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')


    total = tasks.count()
    done = tasks.filter(is_done=True).count()
    doing = tasks.filter(is_done=False).count()
    context = {
        "tasks":tasks,
        "done":done,
        "doing":doing,
        "total":total,
    }
    return render(request,"list/list.html",context)


@login_required
def delete_task(request,pk):
    task = get_object_or_404(Task,pk=pk,user=request.user)
    if request.method =="POST":
        task.delete()
    return redirect("main")

@login_required
def done(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        task.is_done = not task.is_done
        task.save()
    return redirect("main")

@login_required
def make_important(request,pk):
    task = get_object_or_404(Task,pk=pk,user=request.user)
    if request.method == "POST":
        task.is_important = not task.is_important
        task.save()
    return redirect("main")

@login_required
def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title")

        if title:
            Task.objects.create(
                user=request.user,
                title=title
            )

    return redirect("main")

def main_frame(request):
    return tasks_for_user(request)