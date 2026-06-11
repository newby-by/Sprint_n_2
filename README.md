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

    - Повторная регистрация пользователя (используется email который уже есть в БД)

2. Авторизация пользователя: 

   Тебе нужно проверить: 

   - Успешная авторизация ранее зарегистрированного пользователя

3. Создание объявления

   Тебе нужно проверить: 
        
   - Успешное создание объявления в любой категории

4. Редактирование объявления 

   Тебе нужно проверить:

   - Успешное редактирование любого поля объявления

   - Редактирование объявления, созданного не тем пользователем, под токеном которого производится редактирование

5. Удаление объявления 

   Тебе нужно проверить:

   - Успешное удаление объявления
