from django.shortcuts import render,redirect
from.models import Notes
def home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content=request.POST.get('content')
        Notes.objects.create(title=title,content=content)
        return redirect('home')
    all_notes=Notes.objects.all()
    return render(request,'home.html',{'notes':all_notes})
def delete_note(request,note_id):
    note=Notes.objects.get(id=note_id)
    note.delete()
    return redirect('home')
def edit_note(request,note_id):
    note=Notes.objects.get(id=note_id)
    if request.method == "POST":
        note.title=request.POST.get('title')
        note.content=request.POST.get('content')
        note.save()
        return redirect('home')
    return render(request,'edit.html',{'note':note})

        


# Create your views here.
