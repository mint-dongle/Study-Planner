from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskModelTests(TestCase):
    def test_str_returns_title(self):
        task = Task(title="Revise calculus", subject="Maths", deadline=date.today())
        self.assertEqual(str(task), "Revise calculus")

    def test_is_overdue_only_for_pending_past_deadline(self):
        yesterday = date.today() - timedelta(days=1)
        tomorrow = date.today() + timedelta(days=1)
        self.assertTrue(Task(deadline=yesterday, completed=False).is_overdue)
        self.assertFalse(Task(deadline=yesterday, completed=True).is_overdue)
        self.assertFalse(Task(deadline=tomorrow, completed=False).is_overdue)

    def test_ordering_pending_first_by_deadline(self):
        done = Task.objects.create(
            title="Done", subject="A", deadline=date.today(), completed=True
        )
        later = Task.objects.create(
            title="Later", subject="A", deadline=date.today() + timedelta(days=5)
        )
        sooner = Task.objects.create(
            title="Sooner", subject="A", deadline=date.today() + timedelta(days=1)
        )
        self.assertEqual(list(Task.objects.all()), [sooner, later, done])


class TaskViewTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(
            title="Read chapter 4",
            subject="Physics",
            deadline=date.today() + timedelta(days=2),
        )

    def test_home_lists_tasks(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Read chapter 4")

    def test_add_task_creates_and_redirects(self):
        response = self.client.post(
            reverse("add_task"),
            {
                "title": "Practice integrals",
                "subject": "Maths",
                "deadline": (date.today() + timedelta(days=3)).isoformat(),
            },
        )
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(Task.objects.filter(title="Practice integrals").exists())

    def test_add_task_rejects_invalid_deadline(self):
        response = self.client.post(
            reverse("add_task"),
            {"title": "Bad", "subject": "Maths", "deadline": "not-a-date"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Task.objects.filter(title="Bad").exists())

    def test_edit_task_updates(self):
        response = self.client.post(
            reverse("edit_task", args=[self.task.id]),
            {
                "title": "Read chapter 5",
                "subject": "Physics",
                "deadline": self.task.deadline.isoformat(),
            },
        )
        self.assertRedirects(response, reverse("home"))
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, "Read chapter 5")

    def test_complete_task_requires_post_and_marks_done(self):
        self.assertEqual(
            self.client.get(reverse("complete_task", args=[self.task.id])).status_code,
            405,
        )
        response = self.client.post(reverse("complete_task", args=[self.task.id]))
        self.assertRedirects(response, reverse("home"))
        self.task.refresh_from_db()
        self.assertTrue(self.task.completed)

    def test_delete_task_requires_post_and_removes(self):
        self.assertEqual(
            self.client.get(reverse("delete_task", args=[self.task.id])).status_code,
            405,
        )
        response = self.client.post(reverse("delete_task", args=[self.task.id]))
        self.assertRedirects(response, reverse("home"))
        self.assertFalse(Task.objects.filter(id=self.task.id).exists())

    def test_missing_task_returns_404(self):
        self.assertEqual(self.client.get(reverse("edit_task", args=[9999])).status_code, 404)
