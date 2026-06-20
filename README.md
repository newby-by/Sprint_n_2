<img src="./resource/python.svg" width="20" height="20"><img src="./resource/pytest.png" width="20" height="20">  

# The test bicycle for Bulletin board app

[See here the site](https://qa-desk.education-services.ru/)

## Acknowledgements

The Praktikum team

My Tomcat that got me up early.
Your 4 a.m. song was so cool.(RIP)

## Requirements
    python~=3.13.13
    allure-pytest
    pytest
    requests

## How to start local 
1. Create venv
```bash
py -3.13 -m venv venv
```
2. Activate venv
```bash
source venv/Scripts/activate
```
3. Install requirements 
```bash
pip install -r requirements.txt
```
4. Run tests
```bash
pytest
```
*Note:* For more details use key `-vv`.
```bash
pytest -vv
```
*Note:* For creating allure reports add `--alluredir=allure-results`.

*Note:* [How to start allure](https://allurereport.org/docs/how-it-works/)

## Test cases

1. Регистрация пользователя: 
   Тебе нужно проверить:

    - Успешная регистрация нового пользователя с уникальным email (генерировать новый email для каждого теста регистрации обязательно)
      
      **Request** 
      ```bash
      curl -X POST -H "Content-Type: application/json" -d '{"email": "jeremyrogers112@example.net", "password": "r8L888eeIWPJm", "submitPassword": "r8L888eeIWPJm"}' https://qa-desk.education-services.ru/api/signup
      ```

      **Ressponse** Status code is `201 Created`
      ```json
      {"user":{"id":152,"name":"User","email":"jeremyrogers112@example.net"},"access_token":{"access_token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MTUyLCJlbWFpbCI6ImplcmVteXJvZ2VyczExMkBleGFtcGxlLm5ldCIsIm5hbWUiOiJVc2VyIiwiaWF0IjoxNzgxMjUzOTAwLCJleHAiOjE3ODEzNDAzMDB9.EAMtfNyxzpTsVMJNrJFMFtZ7I9IzP5yK04U70eGh02w"}}
      ```
   
      **DONE** `TestSignUpAPI.test_register_user_with_all_data`

    - Повторная регистрация пользователя (используется email который уже есть в БД)

      **Response**: Status code is `400 Bad Request`
      ```json
         {
            "statusCode": 400,
            "message": "Почта уже используется"
         }
      ```
     
     **DONE** `TestSignUpAPI.test_register_user_with_existent_user`


2. Авторизация пользователя: 

   Тебе нужно проверить: 

   - Успешная авторизация ранее зарегистрированного пользователя

   ```bash
   curl -X POST -H "Content-Type: application/json" -d '{"email": "ebrown@example.net", "password": "1pYZJtmQSnfX8"}' https://qa-desk.education-services.ru/api/signin

   ```


   **DONE** `TestSignInAPI.test_sign_in_registered_user_with_expected_data`

   **Reponse** Status code is `201 Created`
   ```json
   {"user":{"id":147,"name":"User","email":"jeremyrogers@example.net","avatar":null,"admin":false},"token":{"access_token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6MTQ3LCJlbWFpbCI6ImplcmVteXJvZ2Vyc0BleGFtcGxlLm5ldCIsIm5hbWUiOiJVc2VyIiwiaWF0IjoxNzgxMjUzNzU2LCJleHAiOjE3ODEzNDAxNTZ9.0DEYsGOImSEk1d2dSrxnW4ni5lVGCcJkBgSFAx9pw8o"}}
   ```

3. Создание объявления

   Тебе нужно проверить: 
        
   - Успешное создание объявления в любой категории
   
   **Reponse** Status code is `201 Created`
   ```json
   {
    "id": 57,
    "name": "Advs",
    "category": "Хобби",
    "condition": "Новый",
    "city": "Москва",
    "description": "Some descriptions",
    "price": 100500,
    "img1": "https://qa-desk.education-services.ru/api/static/1781254264575-626345860-1.Ð§ÐµÑÐ½ÑÐ¹ÐºÐ¾ÑÑÑÑÐ±ÐºÐ¾Ð¹.jpg",
    "img2": "https://qa-desk.education-services.ru/api/static/1781254264576-675566659-2.Ð¥Ð°ÑÐºÐ¸.jpg",
    "owner": 113,
    "updatedAt": "2026-06-12T08:51:04.603Z",
    "createdAt": "2026-06-12T08:51:04.603Z",
    "img3": null,
    "isFavorite": null
   }
   ```
   **DONE** `TestCreateListingAPI.test_create_listing_without_images`

4. Редактирование объявления 

   Тебе нужно проверить:

   - Успешное редактирование любого поля объявления
   
   **DONE** `TestUpdateListingAPI.test_update_listing_with_all_fields`

   - Редактирование объявления, созданного не тем пользователем, под токеном которого производится редактирование

   **DONE** `TestUpdateListingAPI.test_update_listing_not_by_author`
   ```json
   {"message":"Оффер не найден или у вас нет прав на его редактирование","error":"Unauthorized","statusCode":401}
   ```

5. Удаление объявления 

   Тебе нужно проверить:

   - Успешное удаление объявления
   
   **Response** Status code is `200 OK`
   
   ```json
    {"message":"Объявление удалено успешно"}
   ```
   **DONE** `TestDeleteListingAPI.test_delete_existent_listing`
