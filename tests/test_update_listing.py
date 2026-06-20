from http import HTTPStatus

import allure

import api
import data


@allure.feature("Test update listing api")
class TestUpdateListingAPI:

    @allure.title("Update a listing with all fields")
    def test_update_listing_with_all_fields(
        self, token_for_user_with_listings, the_first_listing
    ):
        listing = data.ListingFormData()
        response = api.ListingApi().update(
            url=data.UPDATE_LISTING_URL + f"/{the_first_listing}",
            form_data=listing.listing_data_form_with_images,
            token=token_for_user_with_listings
        )

        assert (
            response.status_code == HTTPStatus.OK
            and
            listing == api.ListingApi.listing_data(response)
        ), (
            f'{response.text} \n{listing.listing_data_form_with_images}'
        )

    @allure.title("Update a listing not by the author is not allowed")
    def test_update_listing_not_by_author(
        self, token_not_author, the_first_listing
    ):
        listing = data.ListingFormData()
        response = api.ListingApi().update(
            url=data.UPDATE_LISTING_URL + f"/{the_first_listing}",
            form_data=listing.listing_data_form_with_images,
            token=token_not_author
        )

        assert (
            response.status_code == HTTPStatus.UNAUTHORIZED
            and
            response.json() == data.ErrorMessage.UPDATE_NOT_AUTHOR
        ), (
            f'{response.text} \n{listing.listing_data_form_with_images}'
        )
