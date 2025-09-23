from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status


class TestSetup(APITestCase):
    def setUp(self):
        # URLS User Module
        self.login_url = 'login'
        self.url_user_list = 'user_list_create'

        # Data
        self.data_user = {
            "email": "user1@email.com",
            "password": "12345678Pass--",
            "fullName": "Antonio Cortez",
        }
        self.data_user_update = {
            "email": "user2@email.com",
            "password": "12345678Pass--",
            "fullName": "Antonio updated Cortez",
        }
        self.user_user = self.save_users(self.data_user)
        self.user_user_update = self.save_users(self.data_user_update)

        url = reverse(self.login_url)
        response = self.client.post(
            url,
            {
                "email": self.data_user['email'],
                "password": self.data_user['password']
            },
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.token = response.data['data']['token']
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.token)

        return super().setUp()

    def save_users(self, user):
        from src.apps.users.api.UserSerializer import UserSerializer
        user_serializer = UserSerializer(data=user)
        if user_serializer.is_valid():
            user_serializer.save()
            return user_serializer.data