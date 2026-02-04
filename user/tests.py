from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import User

class UserAPITestCase(APITestCase):
    def  test_create_user(self):
        url = reverse('user-create')
        data = {'username': 'testuser', 'phone': '1234567890'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.get().username, 'testuser')

    def test_create_user_without_phone(self):
        url = reverse('user-create')
        data = {'username': 'testuser2 no phone'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.get().username, 'testuser2 no phone')
        self.assertIsNone(User.objects.get().phone)    

    def test_get_method_not_allowed_on_create(self):
        url = reverse('user-create')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)    


    # egde case: creating user with empty username
    
    def test_create_user_empty_username(self):
        url = reverse('user-create')
        data = {'username': '', 'phone': '1234567890'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 0)

    # edge case: creating user with very long username

    def test_create_user_long_username(self):
        url = reverse('user-create')
        long_username = 'a' * 151  # Assuming max_length is 150
        data = {'username': long_username, 'phone': '1234567890'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 0)

    # edge case: creating user with invalid phone number format

    def test_create_user_invalid_phone(self):
        url = reverse('user-create')
        data = {'username': 'testuser3', 'phone': 'invalid_phone'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 0)

    # edge case: creating user with missing username field
    def test_create_user_missing_username(self):
        url = reverse('user-create')
        data = {'phone': '1234567890'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 0)
