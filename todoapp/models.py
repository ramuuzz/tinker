from django.db import models
from django.utils import timezone

class Todo(models.Model):
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.title
    
    def is_expired(self):
        """Check if todo is older than 1 minute"""
        return timezone.now() > self.created_at + timezone.timedelta(minutes=1)
    
    class Meta:
        ordering = ['-created_at']