import logging
import requests
from pathlib import Path
from dotenv import load_dotenv
from os import getenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, CommandHandler, filters

logger = logging.getLogger(__name__)
load_dotenv(dotenv_path=Path(__file__).resolve().parent / '.env')

tg_bot_token = getenv("TELEGRAM_BOT_TOKEN")
chat_id = getenv("TELEGRAM_CHAT_ID")
logger.info("Telegram bot token and chat ID loaded from environment variables.")


def send_message(token: str, chat_id: str, text: str, notified: bool):
    logger.info("Function 'send_message' started.")

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        'chat_id': chat_id,
        'text': text,
        'disable_notification': "true" if notified else "false"
    }
    response = requests.post(url, data=data)
    logger.info("Message sent via Telegram bot.")

    return response.json()


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"""Привет чувак! Я бот, который поможет тебе узнать о доступности записи на визу США.
                                    
Мои команды:
/start - начать общение с ботом (это сообщение)
/help - получить помощь по использованию бота
/start_check - начать проверку доступности записи на визу
/stop_check - остановить проверку доступности записи на визу
/assistent - позвать ассистента

Если че не так, пиши моему создателю. ББ"""
)
    

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"""Чтобы использовать этого бота, просто отправь команду /start_check для начала проверки доступности записи на визу США.

Чтобы остановить проверку, отправь команду /stop_check.

Для особых кутак басов можно позвать рил шарящего чувака с помощью команды /assistent."""
)


async def assistent_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Зову ассистента для инвалидов...\nЖди")
    send_message(tg_bot_token, chat_id, "Пользователь попросил ассистента. Свяжись с ним пожалуйста.", True)


async def start_check_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Проверка доступности записи на визу США начата.\nЭто заглушка, сообщи создателю если видишь это сообщение!!!")


async def stop_check_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Проверка доступности записи на визу США остановлена.\nЭто заглушка, сообщи создателю если видишь это сообщение!!!")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    await update.message.reply_text(f"Пиши че хочешь, я все равно не понимаю ничего кроме команд. Попробуй /help - команда для помощи инвалидам.")

