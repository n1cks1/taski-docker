from http import HTTPStatus

from django.urls import reverse
from rest_framework.test import APITestCase

from .models import Task


class TaskAPITests(APITestCase):
    def test_create_complete_and_delete_task(self):
        response = self.client.post(
            reverse('task-list'),
            {
                'title': 'Проверить контейнеры',
                'description': 'Запустить тесты',
            },
            format='json',
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)
        task_url = reverse('task-detail', args=[response.data['id']])

        response = self.client.get(reverse('task-list'))
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(len(response.data), 1)

        response = self.client.patch(task_url, {'completed': True})
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertTrue(Task.objects.get().completed)

        response = self.client.delete(task_url)
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertFalse(Task.objects.exists())
