
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

User = get_user_model()


class AuthAPITest(APITestCase):

    def setUp(self):
        self.register_url = "/register/"
        self.login_url = "/login/"
        self.logout_url = "/logout/"

        self.user_data = {
            "username": "testuser",
            "email": "test@gmail.com",
            "password": "1234",
            "role": "Patient"
        }


    def test_register_user_success(self):
        response = self.client.post(self.register_url, self.user_data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)


    def test_login_success(self):
        User.objects.create_user(
            username="testuser",
            email="test@gmail.com",
            password="1234"
        )

        response = self.client.post(self.login_url, {
            "username": "testuser",
            "password": "1234"
        })

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("message", response.data)


    def test_login_invalid_credentials(self):
        User.objects.create_user(
            username="testuser",
            email="test@gmail.com",
            password="1234"
        )

        response = self.client.post(self.login_url, {
            "username": "testuser",
            "password": "wrongpassword"
        })

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


    def test_session_created(self):
        User.objects.create_user(
            username="testuser",
            email="test@gmail.com",
            password="1234"
        )

        response = self.client.post(self.login_url, {
            "username": "testuser",
            "password": "1234"
        })


        self.assertTrue("_auth_user_id" in self.client.session)


    def test_access_protected_route_after_login(self):
        user = User.objects.create_user(
            username="testuser",
            email="test@gmail.com",
            password="1234"
        )


        self.client.login(username="testuser", password="1234")


        response = self.client.get("/dashboard/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)


    def test_access_protected_route_without_login(self):
        response = self.client.get("/dashboard/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


    def test_logout(self):
        user = User.objects.create_user(
            username="testuser",
            email="test@gmail.com",
            password="1234"
        )


        self.client.login(username="testuser", password="1234")

        response = self.client.post(self.logout_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)


        self.assertFalse("_auth_user_id" in self.client.session)