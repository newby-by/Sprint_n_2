import allure
import requests


class ListingApi:
    def __int__(self):
        self._response = None

    @allure.step("Create a listing with data {form_data}")
    def create(self, *, url, form_data=None, token=None):
        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        self._response = requests.post(
            url=url,
            files=form_data,
            headers=headers,
        )
        return self._response
    
    @allure.step("Update a listing with data {form_data}")
    def update(self, *, url, form_data=None, token=None):
        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        self._response = requests.patch(
            url=url,
            files=form_data,
            headers=headers,
        )
        return self._response
    
    @allure.step("Get a list of listing for a user")
    def get_list(self, *, url, token=None):
        headers = {
            "Authorization": f"Bearer {token}"
        }
        self._response =  requests.get(
            url=url,
            headers=headers
        )
        return self._response
    
    @allure.step("Delete a listing")
    def delete(self, *, url, token=None):
        headers = {
            "Authorization": f"Bearer {token}"
        }
        self._response =  requests.delete(
            url=url,
            headers=headers
        )
        return self._response

    @staticmethod
    def listing_data(response):
        data = response.json()
        return {
            "name": data["name"],
            "category": data["category"],
            "condition": data["condition"],
            "city": data["city"],
            "description": data["description"],
            "price": data["price"],
        }

    @staticmethod
    def listing_data_with_images(response):
        data = response.json()
        return {
            "name": data["name"],
            "category": data["category"],
            "condition": data["condition"],
            "city": data["city"],
            "description": data["description"],
            "price": data["price"],
            "images": [data["img1"], data["img2"], data["img3"]]
        }
