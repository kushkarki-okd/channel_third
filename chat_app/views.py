from django.shortcuts import render,redirect
from .models import chat,Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
@login_required
def index(request):
    return render(request,'app/index.html')
@login_required
def room(request, room_name):
    group=Group.objects.filter(name=room_name).first()
    chats=[]
    if group :
        chats=chat.objects.filter(group=group)
    else:
        
        group=Group(name=room_name)
        group.save()
    return render(request, 'app/room.html', {'room_name': room_name,'chats':chats,  "user": request.user,})

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")

        if password == confirm and username and password:
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(username=username, password=password)
                login(request, user)
                return redirect("room", room_name="room")
            else:
                error = "Username already exists."
        else:
            error = "Passwords do not match or fields are empty."
        return render(request, "app/register.html", {"error": error})

    return render(request, "app/register.html")


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("chat_room", room_name="lobby")
    else:
        form = AuthenticationForm()
    return render(request, "app/login.html", {"form": form})


@login_required
def logout_view(request):
    logout(request)
    return redirect("login")

