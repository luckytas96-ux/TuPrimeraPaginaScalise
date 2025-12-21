from django.urls import path
from .views import inbox, send_message

app_name = "messenger"

urlpatterns = [
    path("messages/", inbox, name="inbox"),
    path("messages/send/", send_message, name="send"),
]