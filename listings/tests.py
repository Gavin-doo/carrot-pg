from rest_framework.test import APITestCase
from django.urls import reverse
from region.models import Region
from rest_framework import status
from .models import Listing
from user.models import User

# Create your tests here.

#  CRUD Test Cases for Listing API

# Test case for Listing API endpoints 
class ListingAPITestCase(APITestCase):
    def setUp(self):
        # Create a test user
        self.user = User.objects.create(username='testuser', phone='1234567890')

        # Create a test region
        self.region = Region.objects.create(name='Test Region')

    # Test for creating a listing
    def test_create_listing(self):
        url = reverse('listing-list')
        data = {
            'user': self.user.id,
            'region': self.region.id,
            'title': 'Test Listing',
            'description': 'This is a test listing.',
            'price': '99.99'
        }
        response = self.client.post(url, data, format='json')

        if response.status_code != status.HTTP_201_CREATED:
            print(response.data)  # Print response data for debugging

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Listing.objects.count(), 1)
        self.assertEqual(Listing.objects.get().title, 'Test Listing')
        self.assertEqual(Listing.objects.get().user, self.user)
        self.assertEqual(Listing.objects.get().region, self.region)
        self.assertEqual(float(Listing.objects.get().price), 99.99)


    # Test for retrieving a listing
    def test_retrieve_listing(self):
        listing = Listing.objects.create(
            user=self.user,
            region=self.region,
            title='Test Listing',
            description='This is a test listing.',
            price='99.99'
        )
        url = reverse('listing-detail', args=[listing.id])
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test Listing')
        self.assertEqual(float(response.data['price']), 99.99)

        print(response.data)  # Print response data for debugging


        # Additional tests for update and delete can be added similarly
        self.assertEqual(response.data['user'], self.user.id)
        self.assertEqual(response.data['region'], self.region.id)   

    # Test for updating a listing
    def test_update_listing(self):
        listing = Listing.objects.create(
            user=self.user,
            region=self.region,
            title='Test Listing',
            description='This is a test listing.',
            price='99.99'
        )
        url = reverse('listing-detail', args=[listing.id])
        data = {
            'user': self.user.id,
            'region': self.region.id,
            'title': 'Updated Listing',
            'description': 'This is an updated test listing.',
            'price': '149.99'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        listing.refresh_from_db()
        self.assertEqual(listing.title, 'Updated Listing')
        self.assertEqual(float(listing.price), 149.99)

        print(response.data)  # Print response data for debugging

    # Test for deleting a listing
    def test_delete_listing(self):
        listing = Listing.objects.create(
            user=self.user,
            region=self.region,
            title='Test Listing',
            description='This is a test listing.',
            price='99.99'
        )
        url = reverse('listing-detail', args=[listing.id])
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Listing.objects.count(), 0)

        print("Delete response status:", response.status_code)  # Print response status for debugging
        print("Listings count after delete:", Listing.objects.count())  # Print listings count after delete


        # Additional tests for filtering listings can be added similarly

        #  create listing without  description
    def test_create_listing_without_description(self):
        url = reverse('listing-list')
        data = {
            'user': self.user.id,
            'region': self.region.id,
            'title': 'Test Listing Without Description',
            'price': '99.99'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Listing.objects.count(), 1)
        listing = Listing.objects.get()
        self.assertEqual(listing.title, 'Test Listing Without Description')
        self.assertIsNone(listing.description)