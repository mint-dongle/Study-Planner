from datetime import date

from django.db import models


class Task(models.Model):
    """A single study task with a subject and deadline."""

    title = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    deadline = models.DateField()
    completed = models.BooleanField(default=False)

    class Meta:
        # Pending tasks first, then earliest deadline first.
        ordering = ["completed", "deadline", "id"]

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        """True when the deadline has passed and the task is still pending."""
        return not self.completed and self.deadline < date.today()
