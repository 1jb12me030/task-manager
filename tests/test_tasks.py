from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from tasks.models import Task


class TaskAPITestCase(APITestCase):
    """
    Test cases for Task API endpoints.
    """

    def setUp(self):
        """
        Set up test user and authentication.
        """
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.other_user = User.objects.create_user(
            username='otheruser',
            email='other@example.com',
            password='otherpass123'
        )
        self.client.force_authenticate(user=self.user)

        # Create sample tasks
        self.task1 = Task.objects.create(
            user=self.user,
            title='Test Task 1',
            description='Description 1',
            completed=False
        )
        self.task2 = Task.objects.create(
            user=self.user,
            title='Test Task 2',
            description='Description 2',
            completed=True
        )

    def test_get_task_list(self):
        """
        Test retrieving list of tasks.
        """
        url = reverse('task-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 2)

    def test_get_task_detail(self):
        """
        Test retrieving a specific task.
        """
        url = reverse('task-detail', kwargs={'pk': self.task1.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test Task 1')

    def test_create_task(self):
        """
        Test creating a new task.
        """
        url = reverse('task-list')
        data = {
            'title': 'New Task',
            'description': 'New Description',
            'completed': False
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 3)
        self.assertEqual(response.data['title'], 'New Task')

    def test_update_task(self):
        """
        Test updating an existing task.
        """
        url = reverse('task-detail', kwargs={'pk': self.task1.pk})
        data = {
            'title': 'Updated Task',
            'description': 'Updated Description',
            'completed': True
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task1.refresh_from_db()
        self.assertEqual(self.task1.title, 'Updated Task')
        self.assertTrue(self.task1.completed)

    def test_partial_update_task(self):
        """
        Test partially updating a task.
        """
        url = reverse('task-detail', kwargs={'pk': self.task1.pk})
        data = {'completed': True}
        response = self.client.patch(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task1.refresh_from_db()
        self.assertTrue(self.task1.completed)

    def test_delete_task(self):
        """
        Test deleting a task.
        """
        url = reverse('task-detail', kwargs={'pk': self.task1.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Task.objects.count(), 1)

    def test_user_can_only_see_own_tasks(self):
        """
        Test that users can only see their own tasks.
        """
        Task.objects.create(
            user=self.other_user,
            title='Other User Task',
            description='Should not be visible'
        )
        url = reverse('task-list')
        response = self.client.get(url)
        self.assertEqual(response.data['count'], 2)

    def test_user_cannot_access_other_user_task(self):
        """
        Test that users cannot access tasks of other users.
        """
        other_task = Task.objects.create(
            user=self.other_user,
            title='Other User Task',
            description='Should not be accessible'
        )
        url = reverse('task-detail', kwargs={'pk': other_task.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_filter_by_completed_status(self):
        """
        Test filtering tasks by completed status.
        """
        url = reverse('task-list')
        response = self.client.get(url, {'completed': 'true'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['title'], 'Test Task 2')

    def test_search_tasks(self):
        """
        Test searching tasks by title or description.
        """
        url = reverse('task-list')
        response = self.client.get(url, {'search': 'Task 1'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)

    def test_pagination(self):
        """
        Test pagination of task list.
        """
        # Create more tasks
        for i in range(15):
            Task.objects.create(
                user=self.user,
                title=f'Task {i}',
                description=f'Description {i}'
            )
        url = reverse('task-list')
        response = self.client.get(url, {'page': 1, 'page_size': 10})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('next', response.data)

    def test_unauthenticated_access_denied(self):
        """
        Test that unauthenticated users cannot access tasks.
        """
        self.client.force_authenticate(user=None)
        url = reverse('task-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_task_with_empty_title(self):
        """
        Test that creating a task with empty title fails.
        """
        url = reverse('task-list')
        data = {
            'title': '',
            'description': 'Description',
            'completed': False
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)