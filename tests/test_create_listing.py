from http import HTTPStatus

import allure

import api
import data


@allure.feature("Test create listing api")
class TestCreateListingAPI:

    @allure.title("Create a listing with correct data")
    def test_create_listing_without_images(self, token):
        listing = data.ListingFormData()
        response = api.ListingApi().create(
            url=data.CREATE_LISTING_URL,
            form_data=listing.listing_data_form,
            token=token
        )

        assert (
            response.status_code == HTTPStatus.CREATED
            and
            listing == api.ListingApi.listing_data(response)
        ), (
            f'{response.text} \n{listing.listing_data_form}'
        )

    @allure.title("Create a listing with correct data")
    def test_create_listing_with_images(self, token):
        listing = data.ListingFormData()
        response = api.ListingApi().create(
            url=data.CREATE_LISTING_URL,
            form_data=listing.listing_data_form_with_images,
            token=token
        )

        assert (
            response.status_code == HTTPStatus.CREATED
            and
            listing == api.ListingApi.listing_data(response)
        ), (
            f'{response.text} \n{listing.listing_data_form_with_images}'
        )
