from django.db import models
from django.conf import settings

class Task(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    title =models.CharField(max_length=255)
    description=models.CharField(max_length=255)
    is_done=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)
    is_important=models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
     
