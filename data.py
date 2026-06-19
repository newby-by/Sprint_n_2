import os

from faker import Faker
from faker_file.providers.jpeg_file import GraphicJpegFileProvider
from faker_file.storages.filesystem import FileSystemStorage


BASE_PATH = os.path.dirname(__file__)
IMAGES_FOR_TEST = "temp_01"
TEMP_PATH = os.path.join(BASE_PATH, IMAGES_FOR_TEST)


BASE_URL = "https://qa-desk.education-services.ru/api"
SIGNUP_URL = BASE_URL + "/signup"
SIGNIN_URL = BASE_URL + "/signin"
CREATE_LISTING_URL = BASE_URL + "/create-listing"
UPDATE_LISTING_URL = BASE_URL + "/update-offer"
LISTING_URL = BASE_URL + "/profile/listings/1"
DELETE_LISTING_URL = BASE_URL + "/listings"


class UserData:

    def __init__(self):
        self.faker = Faker()
        self.user = dict()

    @property
    def email(self):
        return self.faker.email()
    
    @property
    def password(self):
        return self.faker.password(
            length=13,
            special_chars=False,
            digits=True, 
            upper_case=True,
            lower_case=True
        )
    
    @property
    def register_user(self):
        _password = self.password
        self.user["email"] = self.email
        self.user["password"] = _password
        self.user["submitPassword"] = _password
        return self.user
    
    @staticmethod
    def login_data(registered_user):
        return {
            "email": registered_user["email"],
            "password": registered_user["password"],
        }
    

class ListingFormData:

    def __init__(self):
        self.faker = Faker()
        self.faker.add_provider(GraphicJpegFileProvider)
        self.form_data = dict()
        self.data = dict()
        self.fields = [
            "name",
            "category",
            "condition",
            "city",
            "description",
            "price",
            "images"
        ]

    @property
    def image_path(self):
        png_file = self.faker.graphic_jpeg_file(
            size=(800, 800),
            prefix="listing_test_image",
            storage=FileSystemStorage(
                root_path=BASE_PATH,
                rel_path=IMAGES_FOR_TEST
            ),
            raw=False
        )
        return png_file.data["filename"]

    @property
    def name(self):
        return self.faker.name()

    @property
    def category(self):
        return self.faker.random_element(
            ["Авто", "Книги", "Садоводство", "Хобби", "Технологии"]
        )

    @property
    def condition(self):
        return self.faker.random_element(
            ["Новый", "Б/У"]
        )

    @property
    def city(self):
        return self.faker.random_element(
            ["Москва", "Санкт-Петербург",
             "Новосибирск", "Екатеринбург",
             "Нижний Новгород", "Казань"]
        )

    @property
    def description(self):
        return self.faker.sentence()
    
    @property
    def price(self):
        return self.faker.random_int(min=1, max=1000)
    
    @property
    def listing_data_form(self):
        self.form_data = (
            ("name", (None, self.name)),
            ("category", (None, self.category)),
            ("condition", (None, self.condition)),
            ("city", (None, self.city)),
            ("description", (None, self.description)),
            ("price", (None, self.price)),
        )
        return self.form_data

    @property
    def listing_data_form_with_images(self):
        self.form_data = (
            ("name", (None, self.name)),
            ("category", (None, self.category)),
            ("condition", (None, self.condition)),
            ("city", (None, self.city)),
            ("description", (None, self.description)),
            ("price", (None, self.price)),
            ("images", (self.faker.word() + ".jpg",
                        open(self.image_path, "rb"),
                        "image/jpeg")),
            ("images", (self.faker.word() + ".jpg",
                        open(self.image_path, "rb"),
                        "image/jpeg")),
            ("images", (self.faker.word() + ".jpg",
                        open(self.image_path, "rb"),
                        "image/jpeg")),
        )
        return self.form_data
    
    @property
    def listing_data(self):
        self.data = {
            "name": self.form_data[0][1][1],
            "category": self.form_data[1][1][1],
            "condition": self.form_data[2][1][1],
            "city": self.form_data[3][1][1],
            "description": self.form_data[4][1][1],
            "price": self.form_data[5][1][1],
        }
        return self.data
    
    @property
    def listing_data_with_images(self):
        self.data = {
            "name": self.form_data[0][1][1],
            "category": self.form_data[1][1][1],
            "condition": self.form_data[2][1][1],
            "city": self.form_data[3][1][1],
            "description": self.form_data[4][1][1],
            "price": self.form_data[5][1][1],
            "images": [img[0] for img in self.form_data[6:]]
        }
        return self.data
    
    def __eq__(self, value):
        if "images" in value:
            for key in self.fields[:-1]:
                if self.data[key] != value[key]:
                    return False
            for img in self.data["images"]:
                if img not in "".join(value):
                    return False
            return True
            
        return all(map(lambda e1, e2: e1 == e2, zip(self.data, value)))


class ErrorMessage:
    SUGNUP_WITH_EXISTENT_USER = {
        "statusCode": 400,
        "message": "Почта уже используется"
    }
    UPDATE_NOT_AUTHOR = {
        "message": "Оффер не найден или у вас нет прав на его редактирование",
        "error": "Unauthorized",
        "statusCode": 401
    }


class Message:
    DELETE_LISTING_200 = {"message":"Объявление удалено успешно"}
