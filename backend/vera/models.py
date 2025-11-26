from django.db import models
from django.contrib.auth.models import User

class Briefing(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='briefings')
    audio_url = models.URLField()
    citations = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Briefing for {self.user.username} at {self.created_at}"
