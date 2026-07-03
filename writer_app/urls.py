from django.urls import path
from writer_app.views import (
    WritingWindowView,
    TextsListView,
    TextDetailView,
    TextEditView,
)

urlpatterns = [
    path("", TextsListView.as_view(), name="texts-list"),
    path("write/", WritingWindowView.as_view(), name="text-create"),
    path("text/<int:pk>/", TextDetailView.as_view(), name="text-detail"),    
    path("text/<int:pk>/edit/", TextEditView.as_view(), name="text-edit"),
]

app_name = "writer_app"
