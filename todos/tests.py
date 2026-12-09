from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskTests(TestCase):
    def test_pagination_five_per_page(self):
        for i in range(7):
            Task.objects.create(title=f"Task {i + 1}")

        res1 = self.client.get(reverse("task_list"))
        self.assertEqual(len(res1.context["page_obj"]), 5)

        res2 = self.client.get(reverse("task_list"), {"page": 2})
        self.assertEqual(len(res2.context["page_obj"]), 2)

    def test_search(self):
        Task.objects.create(title="Buy milk")
        Task.objects.create(title="Study Django")

        res = self.client.get(reverse("task_list"), {"q": "milk"})
        self.assertContains(res, "Buy milk")
        self.assertNotContains(res, "Study Django")

    def test_add_edit_complete_delete(self):
        self.client.post(reverse("task_list"), {"title": "Read book"})
        task = Task.objects.get(title="Read book")

        self.client.post(reverse("task_edit", args=[task.pk]), {"title": "Read Django book"})
        task.refresh_from_db()
        self.assertEqual(task.title, "Read Django book")

        self.client.post(reverse("task_complete", args=[task.pk]))
        task.refresh_from_db()
        self.assertTrue(task.completed)

        self.client.post(reverse("task_delete", args=[task.pk]))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
