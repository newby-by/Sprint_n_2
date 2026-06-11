import pytest

import api
import data


@pytest.fixture(scope="function")
def registred_user():
    user_data = data.UserData().register_user
    api.UserApi().register(
            url=data.SIGNUP_URL,
            payload=user_data
    )
    return user_data
