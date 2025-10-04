# sender_stand_request.py
import requests
import configuration

def get_logs():
    return requests.get(configuration.URL_SERVICE + configuration.LOG_MAIN_PATH)

def post_new_user(body):
    return requests.post(
        configuration.URL_SERVICE + "/api/v1/users",
        json=body,
        headers={"Content-Type": "application/json"}
    )

# НОВАЯ ФУНКЦИЯ для получения таблицы пользователей
def get_users_table():
    return requests.get(configuration.URL_SERVICE + "/api/db/resources/user_model.csv")