from django.contrib import admin
from writer_app.models import Text


@admin.register(Text)
class TextAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title", "text")
    ordering = ("-created_at",)