from http import HTTPStatus

import allure

import api
import data


@allure.feature("Test delete listing api")
class TestDeleteListingAPI:

    @allure.title("Delete a existent listing")
    def test_delete_existent_listing(
        self, token_for_user_with_listings, the_first_listing
    ):
        response = api.ListingApi().delete(
            url=data.DELETE_LISTING_URL + f"/{the_first_listing}",
            token=token_for_user_with_listings
        )

        assert (
            response.status_code == HTTPStatus.OK
            and response.json() == data.Message.DELETE_LISTING_200
        ), (
            f'{response.text}'
        )
