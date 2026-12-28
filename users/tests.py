from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class UserCRUDTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )

    def test_user_list(self):
        response = self.client.get(reverse('users:user_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'testuser')

    def test_user_create(self):
        response = self.client.post(reverse('users:user_create'), {
            'username': 'newuser',
            'password1': 'newpass123',
            'password2': 'newpass123',
            'first_name': 'New',
            'last_name': 'User'
        })
        self.assertEqual(response.status_code, 302)  # редирект после создания
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_user_update(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(reverse('users:user_update', args=[self.user.id]), {
            'first_name': 'Updated',
            'last_name': 'Name',
            'username': 'testuser'
        })
        self.assertEqual(response.status_code, 302)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, 'Updated')

    def test_user_delete(self):
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(reverse('users:user_delete', args=[self.user.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(User.objects.filter(username='testuser').exists())
# Create your tests here.
