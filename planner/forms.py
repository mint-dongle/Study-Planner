from django import forms

from .models import Task


class TaskForm(forms.ModelForm):
    """Validated form for creating and editing tasks."""

    class Meta:
        model = Task
        fields = ["title", "subject", "deadline"]
        widgets = {
            "deadline": forms.DateInput(attrs={"type": "date"}),
        }
