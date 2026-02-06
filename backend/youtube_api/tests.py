from django.test import TestCase, override_settings
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from django.urls import reverse

@override_settings(CACHES={
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "unique-snowflake",
    }
})
class ChannelStatsTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.url = reverse('channel_stats')

    def test_unauthenticated_access(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 403)

    def test_authenticated_no_social_token(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.url)
        # Should return 400 because no YouTube account is connected
        self.assertEqual(response.status_code, 400)
