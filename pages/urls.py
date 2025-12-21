from django.urls import path
from .views import (
    PageListView,
    PageDetailView,
    PageCreateView,
    PageUpdateView,
    PageDeleteView,
)

app_name = "pages"

urlpatterns = [
    path('pages/', PageListView.as_view(), name='list'),
    path('pages/create/', PageCreateView.as_view(), name='create'),
    path('pages/<slug:slug>/', PageDetailView.as_view(), name='detail'),
    path('pages/<slug:slug>/update/', PageUpdateView.as_view(), name='update'),
    path('pages/<slug:slug>/delete/', PageDeleteView.as_view(), name='delete'),
]