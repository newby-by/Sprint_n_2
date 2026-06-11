from faker import Faker


BASE_URL = "https://qa-desk.education-services.ru/api"
SIGNUP_URL = BASE_URL + "/signup"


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



class ErrorMessage:
    SUGNUP_WITH_EXISTENT_USER = {
        "statusCode": 400,
        "message": "Почта уже используется"
    }