import allure
import requests


class UserApi:
    def __int__(self):
        self._response = None

    @allure.step("Register the user with data {payload}")
    def register(self, *, url, payload=None):
        headers = {"Content-Type": "application/json"}
        self._response =  requests.post(
            url=url,
            json=payload,
            headers=headers
        )
        return self._response
    
    @allure.step("Sign in the user with data {payload}")
    def signin(self, *, url, payload=None):
        headers = {"Content-Type": "application/json"}
        self._response =  requests.post(
            url=url,
            json=payload,
            headers=headers
        )
        return self._response
    
    @staticmethod
    def get_email(response):
        return response.json()["user"]["email"]
