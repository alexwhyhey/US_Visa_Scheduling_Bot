import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import os

load_dotenv()

user_code = os.getenv("user_code")
consule_point_code = os.getenv("consule_point_code")

data = {
    "user[email]": os.getenv("email"),
    "user[password]": os.getenv("password"),
    "policy_confirmed": 1,
    "commit": "Войти"
}


def csrf(r: requests.Response) -> str:
    """
    Получаем CSRF токен из cookies
    """

    soup = BeautifulSoup(r.text, "html.parser")

    csrf = soup.find("meta", attrs={"name": "csrf-token"})

    return str(csrf["content"]) if csrf else ""


def headers(method: str, r: requests.Response = None) -> dict:
    if method == "GET":
        return {
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9,ru;q=0.8"
        }
    
    elif method == "POST":
        return {
            "Host": "ais.usvisa-info.com",
            "Origin": "https://ais.usvisa-info.com",
            "Referer": "https://ais.usvisa-info.com/ru-kz/niv/users/sign_in",
            "Accept": "*/*;q=0.5, text/javascript, application/javascript, application/ecmascript, application/x-ecmascript",
            "Accept-Language": "en-US,en;q=0.9,ru;q=0.8",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "X-Requested-With": "XMLHttpRequest",
            "X-CSRF-Token": csrf(r),
        }
    
    elif method == "JSON":
        return {
            "Host": "ais.usvisa-info.com",
            "Referer": "https://ais.usvisa-info.com/ru-kz/niv/schedule/72171083/appointment?confirmed_limit_message=1&commit=Continue",
            "Accept": "application/json, text/javascript, */*; q=0.01",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9,ru;q=0.8",
            "X-Requested-With": "XMLHttpRequest",
            "X-CSRF-Token": csrf(r),
        }


def headers_text(method: str, csrf_token: str) -> dict:
    if method == "GET":
        return {
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9,ru;q=0.8"
        }
    
    elif method == "POST":
        return {
            "Host": "ais.usvisa-info.com",
            "Origin": "https://ais.usvisa-info.com",
            "Referer": "https://ais.usvisa-info.com/ru-kz/niv/users/sign_in",
            "Accept": "*/*;q=0.5, text/javascript, application/javascript, application/ecmascript, application/x-ecmascript",
            "Accept-Language": "en-US,en;q=0.9,ru;q=0.8",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "X-Requested-With": "XMLHttpRequest",
            "X-CSRF-Token": csrf_token,
        }
    
    elif method == "JSON":
        return {
            "Host": "ais.usvisa-info.com",
            "Referer": "https://ais.usvisa-info.com/ru-kz/niv/schedule/72171083/appointment?confirmed_limit_message=1&commit=Continue",
            "Accept": "application/json, text/javascript, */*; q=0.01",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9,ru;q=0.8",
            "X-Requested-With": "XMLHttpRequest",
            "X-CSRF-Token": csrf_token,
        }