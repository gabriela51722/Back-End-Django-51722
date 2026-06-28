from django.test import TestCase, override_settings
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from sklep.models import Profil


@override_settings(CELERY_TASK_ALWAYS_EAGER=True, CELERY_TASK_EAGER_PROPAGATES=True)
class WarstwaTechnicznaTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testowy_user', password='Password123')
        self.client.force_authenticate(user=self.user)

    def test_middleware_adds_time_header(self):
        response = self.client.get('/api/books/')
        self.assertIn('X-Request-Time', response)
        print(f"\n Znaleziono nagłówek X-Request-Time: {response['X-Request-Time']}s")

        def test_signal_creates_profil(self):
            nowy_user = User.objects.create_user(username='test_techniczny', password='Password123')
            profil_istnieje = Profil.objects.filter(user=nowy_user).exists()
            self.assertTrue(profil_istnieje)
            print("\nAutomatycznie utworzono Profil dla użytkownika.")