from rest_framework.test import APITestCase
from django.urls import reverse
from region.models import Region
from django.contrib.auth.models import User
from rest_framework import status

# Create your tests here.

class RegionAPITestCase(APITestCase):
    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.client.login(username='testuser', password='testpass')

        # Create some test regions
        self.region1 = Region.objects.create(name='Region 1')
        self.region2 = Region.objects.create(name='Region 2')

    def test_list_regions(self):
        url = reverse('region-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_create_region(self):
        url = reverse('region-list-create')
        data = {'name': 'Region 3'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Region.objects.count(), 3)

    def test_retrieve_region(self):
        url = reverse('region-detail', args=[self.region1.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Region 1')

    def test_update_region(self):
        url = reverse('region-detail', args=[self.region1.id])
        data = {'name': 'Updated Region 1'}
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.region1.refresh_from_db()
        self.assertEqual(self.region1.name, 'Updated Region 1')

    def test_delete_region(self):
        url = reverse('region-detail', args=[self.region1.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Region.objects.count(), 1)

    def test_list_region_names(self):
        url = reverse('region-name-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        self.assertIn('Region 1', [region['name'] for region in response.data])
        self.assertIn('Region 2', [region['name'] for region in response.data])
