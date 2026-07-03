from django.db import models
from datetime import datetime

# Create your models here.
class Text(models.Model):
    title = models.CharField(
        max_length=255,
        default=datetime.now
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Text from {self.created_at.strftime('%Y-%m-%d %H:%M')}"