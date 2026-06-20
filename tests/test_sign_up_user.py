from http import HTTPStatus

import allure

import api
import data


@allure.feature("Test sign up user api")
class TestSignUpAPI:

    @allure.title("Register a user with correct data")
    def test_register_user_with_all_data(self):
        user_data = data.UserData().register_user
        response = api.UserApi().register(
            url=data.SIGNUP_URL,
            payload=user_data
        )

        assert (
            response.status_code == HTTPStatus.CREATED
            and user_data['email'] == api.UserApi.get_email(response)
        ), (
            f'{response.text}'
        )

    @allure.title("Register a user with existent user data")
    def test_register_user_with_existent_user(self, registred_user):
        response = api.UserApi().register(
            url=data.SIGNUP_URL,
            payload=registred_user
        )

        assert (
            response.status_code == HTTPStatus.BAD_REQUEST
            and
            response.json() == data.ErrorMessage.SUGNUP_WITH_EXISTENT_USER
        ), (
            f'{response.text}'
        )
