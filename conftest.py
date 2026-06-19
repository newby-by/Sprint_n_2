import os
import shutil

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


@pytest.fixture(scope="function")
def signin_user_data(registred_user):
    return data.UserData.login_data(registred_user)


@pytest.fixture(scope="function")
def token(signin_user_data):
    response = api.UserApi().signin(
            url=data.SIGNIN_URL,
            payload=signin_user_data
    )

    return response.json()["token"]["access_token"]


@pytest.fixture(scope="function")
def token_not_author():
    user_data = data.UserData().register_user
    api.UserApi().register(
            url=data.SIGNUP_URL,
            payload=user_data
    )

    response = api.UserApi().signin(
            url=data.SIGNIN_URL,
            payload=data.UserData.login_data(user_data)
    )

    return response.json()["token"]["access_token"]


@pytest.fixture(scope="function")
def token_for_user_with_listings(token):
    listing = data.ListingFormData()
    api.ListingApi().create(
        url=data.CREATE_LISTING_URL,
        form_data=listing.listing_data_form_with_images,
        token=token
    )
    api.ListingApi().create(
        url=data.CREATE_LISTING_URL,
        form_data=listing.listing_data_form_with_images,
        token=token
    )

    return token


@pytest.fixture(scope="function")
def the_first_listing(token_for_user_with_listings):
    response = api.ListingApi().get_list(
            url=data.LISTING_URL,
            token=token_for_user_with_listings
    )
    return [l["id"] for l in response.json()["offers"]][0]


@pytest.fixture(scope='session', autouse=True)
def clear_folder():
    yield
    if os.path.exists(data.TEMP_PATH):
        shutil.rmtree(data.TEMP_PATH)
