"""Seed generic demo tasks so the UI can be tried/screenshot immediately.

Usage: python manage.py seed_demo
Idempotent: re-running updates the same demo rows instead of duplicating them.
"""
from datetime import date, timedelta

from django.core.management.base import BaseCommand

from planner.models import Task

DEMO_TASKS = [
    ("Revise calculus chapter 4", "Mathematics", -1, False),   # overdue demo
    ("Finish physics problem set", "Physics", 1, False),
    ("Read history notes", "History", 3, False),
    ("Submit chemistry lab report", "Chemistry", 5, False),
    ("Complete vocabulary flashcards", "English", -2, True),
]


class Command(BaseCommand):
    help = "Create/update generic demo study tasks (no personal data)."

    def handle(self, *args, **options):
        today = date.today()
        for title, subject, offset, completed in DEMO_TASKS:
            Task.objects.update_or_create(
                title=title,
                defaults={
                    "subject": subject,
                    "deadline": today + timedelta(days=offset),
                    "completed": completed,
                },
            )
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(DEMO_TASKS)} demo tasks."))
