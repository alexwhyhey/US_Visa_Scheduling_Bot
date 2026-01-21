import logging
from os import getenv
import asyncio
from dotenv import load_dotenv
from pathlib import Path
from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from telegram_bot import *
from availability_info import is_any_appointment_available
from telegram.ext import ApplicationBuilder


logging.basicConfig(filename="main.log", level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv(dotenv_path=Path(__file__).resolve().parent / '.env')
service = Service(getenv("DRIVER_PATH"))
check = True
#driver = webdriver.Chrome(service=service)
logger.info("Module 'main.py' is ready.")

def availability_messages_converter(text: str) -> str:

    match text:
        case "auth_page: authentication failed":
            return "Ошибка аутентификации на сайте записи на визу."
        case "check_available_appointments: appointments available":
            return "!!! Есть запись на визу!!! Срочно проверь!!!"
        case "check_available_appointments: appointments not available":
            return "Записи на визу нет."
        case "check_available_appointments: error occurred":
            return "Ошибка при проверке доступности записи на визу. Проверь сайт вручную!!!"
        case _:
            return "Неизвестный ответ по доступности записи на визу."

async def processing_avialability_check():
    logger.info("Function 'processing_avialability_check' started.")
    
    for i in range(8):
        driver = webdriver.Chrome(service=service)
        logger.info(f"Starting availability check iteration {i+1}/8.")

        message = is_any_appointment_available(driver)
        logger.info(f"Availability check result: {message}")

        converted_message = availability_messages_converter(message)
        logger.info(f"Converted message: {converted_message}")

        res = send_message(tg_bot_token, chat_id, f"{i+1} | 8\n\n{converted_message}", False if "!!!" in converted_message else True)
        logger.info(f"Message sent result: {res}")

        driver.quit()
        logger.info("WebDriver session ended.")

        if i != 8 and check:
            await asyncio.sleep(60*30)
            i += 1

        else:
            logger.info("Availability check process completed or stopped by user.")
            break

async def start_check_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Проверка доступности записи на визу США запущена!")
    check = True
    logger.info("Starting availability check process from Telegram command.")

    asyncio.create_task(processing_avialability_check())


async def stop_check_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Проверка доступности записи на визу США остановлена!")
    check = False
    logger.info("Stopping availability check process from Telegram command.")


def main():
    app = ApplicationBuilder().token(tg_bot_token).build()
    logger.info("Telegram bot application built.")

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("assistent", assistent_command))
    app.add_handler(CommandHandler("start_check", start_check_command))
    app.add_handler(CommandHandler("stop_check", stop_check_command))
    logger.info("Command handlers added to the bot application.")

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    logger.info("Message handler added to the bot application.")

    print("Bot is running...")
    app.run_polling()
    logger.info("Telegram bot is polling for updates.")

if __name__ == "__main__":
    main()

"""
for i in range(8):

    if is_any_appointment_available(driver):
        #send_message(tg_bot_token, chat_id, "!!! Есть запись на визу!!! Срочно проверь!!!", "false")
        break
    else:
        #send_message(tg_bot_token, chat_id, f"Попытка {i+1}/8: Записи нет.", "true")
        print(f"Попытка {i+1}/8: Записи нет.")


    if i != 8:
        sleep(60*30)
        i += 1
    else:
        break
"""