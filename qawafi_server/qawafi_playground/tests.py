from django.test import TestCase
from django.urls import reverse


class PlaygroundViewTests(TestCase):
    def test_status_endpoint(self):
        response = self.client.get(reverse("qawafi_playground:status"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("analyzer_ready", response.json())
