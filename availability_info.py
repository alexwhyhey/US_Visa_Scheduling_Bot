import logging
from os import getenv
from pathlib import Path
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver import ActionChains as Actions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)
load_dotenv(dotenv_path=Path(__file__).resolve().parent / '.env')
logger.info("Module availability_info.py is ready.")

def auth_page(driver: webdriver, login: str, password: str, group_id: str) -> str:
    logger.info("Function 'auth_page' started.")

    try:
        driver.get("https://ais.usvisa-info.com/ru-kz/niv/users/sign_in")
        logger.info("Page loaded.")

        wait = WebDriverWait(driver, 10)

        login_input = wait.until(
            EC.presence_of_element_located((By.ID, "user_email"))
        )
        password_input = driver.find_element(By.ID, "user_password")
        checkbox = driver.find_element(By.ID, "policy_confirmed")
        logger.info("Filling in credentials.")

        Actions(driver)\
            .move_to_element(checkbox)\
            .pause(1)\
            .click()\
            .pause(1)\
            .perform()
        logger.info("Checkbox clicked.")

        login_input.send_keys(login)
        password_input.send_keys(password)
        password_input.send_keys(Keys.RETURN)
        logger.info("Submitted login form.")

        wait.until(EC.url_contains(group_id))
        logger.info("Login successful!")
        logger.info("Function 'auth_page' completed successfully.")
        return "auth_page: authentication successful"

    except Exception as e:
        logger.error(f"Error during authentication: {e}")
        logger.info("Function 'auth_page' failed.")
        return "auth_page: authentication failed"


def check_available_appointments(driver: webdriver, user_id: str) -> str:
    logger.info("Function 'check_available_appointments' started.")

    try:
        wait = WebDriverWait(driver, 10)
        unaccessible_message = "В данный момент запись невозможна."

        driver.get(f"https://ais.usvisa-info.com/ru-kz/niv/schedule/{user_id}/payment")
        wait.until(EC.url_contains("payment"))
        logger.info("Payment page loaded.")

        is_payment_available = driver.find_elements(By.XPATH, "/html/body/div[4]/main/div[4]/div[1]/div[2]/h3")
        is_scheduling_available_astana = driver.find_elements(By.XPATH, "/html/body/div[4]/main/div[4]/div[2]/table/tbody/tr[1]/td[2]")
        is_scheduling_available_almaty = driver.find_elements(By.XPATH, "/html/body/div[4]/main/div[4]/div[2]/table/tbody/tr[2]/td[2]")
        logger.info("Getted appointment availability elements.")

        if unaccessible_message in is_payment_available[0].text and \
        unaccessible_message in is_scheduling_available_astana[0].text and \
        unaccessible_message in is_scheduling_available_almaty[0].text:
            logger.info("No appointments available.")

            return "check_available_appointments: appointments not available"
        
        else:
            logger.info("Appointments are available!")
            logger.info("Function 'check_available_appointments' completed successfully.")

            return "check_available_appointments: appointments available"
        
    except Exception as e:
        logger.error(f"Error during appointment check: {e}")
        logger.info("Function 'check_available_appointments' failed.")

        return "check_available_appointments: error occurred"


def is_any_appointment_available(driver: webdriver) -> str:
    logger.info("Function 'is_any_appointment_available' started.")

    LOGIN = getenv("SCHEDULER_LOGIN")
    PASSWORD = getenv("SCHEDULER_PASSWORD")
    GROUP_ID = getenv("GROUP_ID")
    USER_ID = getenv("USER_ID")
    logger.info("Credentials loaded from environment variables.")

    try:
        
        if auth_page(driver, LOGIN, PASSWORD, GROUP_ID) == "auth_page: authentication successful":
            logger.info("Authentication successful.")

            if check_available_appointments(driver, USER_ID) == "check_available_appointments: appointments available":
                logger.info("Appointments are available!")

                return "check_available_appointments: appointments available"
            
            elif check_available_appointments(driver, USER_ID) == "check_available_appointments: appointments not available":
                logger.info("No appointments available.")

                return "check_available_appointments: appointments not available"
            
            else:
                logger.error("Error occurred while checking appointments.")

                return "check_available_appointments: error occurred"
            
        else:
            logger.error("Authentication failed.")

            return "auth_page: authentication failed"

    except Exception as e:
        return "Error in is_any_appointment_available: " + str(e)


if __name__ == "__main__":
    logger.error("availability_info.py is being run as the main module.")
    print("This module is intended to be imported, not run directly.")