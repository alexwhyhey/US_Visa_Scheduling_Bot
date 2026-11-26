import random
from time import sleep
import json
import requests
import data
import logging


logger = logging.getLogger(__name__)
session = requests.Session()
csrf_token = ""


logging.basicConfig(level=logging.INFO)


def main():
    while True:
        try:
            csrf_token = init(session)

            logging.info("main:Cookies: %s", session.cookies.get_dict())
            logging.info("main:CSRF Token: %s", csrf_token)

            while True:
                available_dates = get_available_dates(session, csrf_token)

                logging.info("main:Доступные даты: %s", available_dates)

                send_to_bot = requests.post(
                    "http://127.0.0.1:5000/remind",
                    json=available_dates
                )

                logging.info("main:Статус отправки: %s", send_to_bot.status_code)

                sleep(random.randint(5, 10))  # Пауза на 10-120 секунд перед следующей проверкой

        
        except requests.exceptions.ConnectionError as e:
            logging.error("Соединение оборвано: %s", e)
            logging.info("main:Сессия сброшена. Перезапуск авторизации...: %s", session.cookies.get_dict())
            
            session.cookies.clear()
            session.headers.clear()
            session.auth = None
            session.proxies.clear()
            session.params.clear()
            
            sleep(5)
            continue

        except Exception:
            logging.exception("Неожиданная ошибка")
            logging.info("main:Сессия сброшена. Перезапуск авторизации...: %s", session.cookies.get_dict())
            
            session.cookies.clear()
            session.headers.clear()
            session.auth = None
            session.proxies.clear()
            session.params.clear()
            
            sleep(5)
            continue




def init(session: requests.Session) -> str:
    # 1. Получаем страницу авторизации
    auth_page = session.get(
        "https://ais.usvisa-info.com/ru-kz/niv/users/sign_in",
        headers=data.headers("GET")
    )

    logging.info(f"auth_page:Статус: {auth_page.status_code}")
    logging.info(f"auth_page:Cookies: {session.cookies.get_dict()}")
    logging.info("---------------------------------------------------------------------")

    sleep(1)


    # 2. Авторизуемся
    login_action_page = session.post(
        "https://ais.usvisa-info.com/ru-kz/niv/users/sign_in",
        headers=data.headers("POST", auth_page),
        data=data.data
    )

    logging.info(f"login_action_page:Статус: {login_action_page.status_code}")
    logging.info(f"login_action_page:Cookies: {session.cookies.get_dict()}")
    logging.info("---------------------------------------------------------------------")

    sleep(1)


    # 3. Получаем страницу подтверждения лимита
    confirmed_limit_page = session.get(
        f"https://ais.usvisa-info.com/ru-kz/niv/schedule/{data.user_code}/appointment?confirmed_limit_message=1&commit=Continue",
        headers=data.headers("GET")
    )

    logging.info(f"confirmed_limit_page:Статус: {confirmed_limit_page.status_code}")
    logging.info(f"confirmed_limit_page:Cookies: {session.cookies.get_dict()}")
    logging.info("---------------------------------------------------------------------")

    return data.csrf(confirmed_limit_page)


# 4. Получаем страницу с доступными датами
def get_available_dates(session: requests.Session, csrf: str) -> json:
    get_appointments_page = session.get(
        f"https://ais.usvisa-info.com/ru-kz/niv/schedule/{data.user_code}/appointment/days/{data.consule_point_code}.json?appointments[expedite]=false",
        headers=data.headers_text("JSON", csrf)
    )

    logging.info(f"get_appointments_page:Статус: {get_appointments_page.status_code}")
    logging.info(f"get_appointments_page:Cookies: {session.cookies.get_dict()}")
    logging.info("---------------------------------------------------------------------")

    if get_appointments_page.status_code != 200:
        raise Exception(f"Ошибка HTTP: {get_appointments_page.status_code}")

    available_dates = json.loads(get_appointments_page.text)

    logging.info(f"get_appointments_page:Доступные даты: {available_dates}")

    return available_dates

if __name__ == "__main__":
    main()
