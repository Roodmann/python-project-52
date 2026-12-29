from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Status

User = get_user_model()


class StatusCRUDTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.status = Status.objects.create(name='Новый')

    def test_status_list_for_anonymous(self):
        """Анонима редиректит на страницу входа"""
        response = self.client.get(reverse('statuses:index'))
        self.assertEqual(response.status_code, 302)
        login_url = reverse('login')
        self.assertRedirects(response, f"{login_url}?next={reverse('statuses:index')}")

    def test_status_list_for_authenticated(self):
        """Залогиненный пользователь видит список статусов"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('statuses:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Новый')

    def test_status_create(self):
        """Успешное создание статуса"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(reverse('statuses:create'), {'name': 'В работе'})
        
        self.assertEqual(response.status_code, 302) # Должен быть редирект
        self.assertTrue(Status.objects.filter(name='В работе').exists())

    def test_status_update(self):
        """Успешное обновление статуса"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(
            reverse('statuses:update', kwargs={'pk': self.status.pk}),
            {'name': 'В процессе'}
        )
        
        self.assertEqual(response.status_code, 302)
        self.status.refresh_from_db()
        self.assertEqual(self.status.name, 'В процессе')

    def test_status_delete(self):
        """Успешное удаление статуса"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(reverse('statuses:delete', kwargs={'pk': self.status.pk}))
        
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Status.objects.filter(pk=self.status.pk).exists())
# Create your tests here.
