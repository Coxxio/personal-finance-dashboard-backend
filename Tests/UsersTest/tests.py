from ..test_setup import TestSetup

from django.urls import reverse

from rest_framework import status


class UsersAPITestCase(TestSetup):

    def data_success_client_JSON(self):
        return {
            "email": "client@ecommerce.com",
            "password": "25414411Aa--",
            "fullName": "Antonio Cortez",
        }

    def data_success_update_JSON(self):
        return {
            "email": "ecommerce2@superadmin.com",
            "fullName": "Antonio updated Cortez"
        }

    def data_invalid_email_JSON(self):
        return {
            "email": "ADMINecommerce.com",
            "password": "25414411Aa--",
            "fullName": "Antonio Cortez",
        }

    def data_repeat_email_JSON(self):
        return {
            "email": "user1@email.com",
            "password": "25414411Aa--",
            "fullName": "Antonio Cortez",
        }

    def data_password(self):
        return {
            "password": "25414411Aa--",
        }

    def test_00_post_success_client(self):
        url = reverse(self.url_user_list)
        response = self.client.post(
            url,
            self.data_success_client_JSON(),
            format="json"
        )

        # Tests
        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
            "Method invalid"
        )

    def test_01_post_fail(self):
        url = reverse(self.url_user_list)
        response = self.client.post(
            url,
            self.data_invalid_email_JSON(),
            format="json"
        )

        # Tests
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_02_post_email_repeat(self):
        url = reverse(self.url_user_list)
        response = self.client.post(
            url,
            self.data_repeat_email_JSON(),
            format="json"
        )

        # Tests
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            "El status code no coincide"
        )
        self.assertEqual(
            response.data['data']['email'][0],
            "Ya existe Usuario con este Email."
        )

    def test_03_update_user(self):
        url = reverse(self.url_user_list)
        response = self.client.patch(
            url,
            self.data_success_update_JSON(),
            format="json"
        )
        print(response.data)
        # Tests
        self.assertEqual(
            response.status_code,
            status.HTTP_202_ACCEPTED,
            "Method invalid"
        )
        self.assertEqual(
            response.data['data']['email'],
            'ecommerce2@superadmin.com'
        )
        self.assertEqual(
            response.data['data']['fullName'],
            'Antonio updated Cortez'
        )

    # def test_07_update_repeat_email_user(self):
    #     url = reverse(self.url_user_list)
    #     response = self.client.patch(
    #         url,
    #         self.data_repeat_email_JSON(),
    #         format="json"
    #     )

    #     # Tests
    #     self.assertEqual(
    #         response.status_code,
    #         status.HTTP_409_CONFLICT,
    #         "El status code no coincide"
    #     )
    #     self.assertEqual(
    #         response.data['msg'],
    #         'this email is already registered with another user'
    #     )

    # def test_08_update_password(self):
    #     url = reverse(self.url_update_pass)
    #     response = self.client.patch(
    #         url,
    #         self.data_password(),
    #         format="json"
    #     )

    #     # Tests
    #     self.assertEqual(
    #         response.status_code,
    #         status.HTTP_202_ACCEPTED,
    #         "El status code no coincide"
    #     )
    #     self.assertEqual(
    #         response.data['msg'],
    #         'Password updated'
    #     )

    # def test_09_delete_user(self):
    #     url = reverse(self.url_retrieve_destroy, kwargs={
    #                   'pk': self.user_client['_id']})
    #     response = self.client.delete(url)

    #     # Tests
    #     self.assertEqual(response.status_code, status.HTTP_202_ACCEPTED)
