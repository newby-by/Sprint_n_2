from http import HTTPStatus

import allure

import api
import data


@allure.feature("Test sign in user api")
class TestSignInAPI:

    @allure.title("Sign in a registered user with correct data")
    def test_sign_in_registered_user_with_expected_data(
        self, signin_user_data
    ):
        response = api.UserApi().signin(
            url=data.SIGNIN_URL,
            payload=signin_user_data
        )

        assert (
            response.status_code == HTTPStatus.CREATED
            and signin_user_data['email'] == api.UserApi.get_email(response)
        ), (
            f'{response.text}'
        )
