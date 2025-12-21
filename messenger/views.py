from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Message

@login_required
def inbox(request):
    messages = Message.objects.filter(
        receiver=request.user
    ).order_by("-created_at")

    return render(request, "messenger/inbox.html", {
        "messages": messages
    })

@login_required
def send_message(request):
    users = User.objects.exclude(id=request.user.id)

    if request.method == "POST":
        receiver_id = request.POST.get("receiver")
        body = request.POST.get("body")

        receiver = User.objects.get(id=receiver_id)

        Message.objects.create(
            sender=request.user,
            receiver=receiver,
            body=body
        )

        return redirect("messenger:inbox")

    return render(request, "messenger/send_message.html", {
        "users": users
    })