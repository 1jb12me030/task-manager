from django.db import models
from django.contrib.auth.models import User


class Task(models.Model):
    """
    Task model representing a task in the task manager.
    """
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='tasks',
        help_text="Owner of the task"
    )
    title = models.CharField(
        max_length=255,
        help_text="Title of the task"
    )
    description = models.TextField(
        blank=True,
        help_text="Detailed description of the task"
    )
    completed = models.BooleanField(
        default=False,
        help_text="Task completion status"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when task was created"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Timestamp when task was last updated"
    )

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'completed']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f"{self.title} - {'Completed' if self.completed else 'Pending'}"