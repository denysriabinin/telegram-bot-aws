import logging
import os

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from nure.db import select

TELEGRAM_API_KEY = os.environ["TELEGRAM_API_KEY"]

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Напишіть дату у форматі дд.мм.рррр, наприклад: 28.12.2026",
    )


async def select_request(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query_date = update.message.text.strip(" \t\n")
    events = select(query_date)

    if len(events) == 0:
        await update.message.reply_text(
            f"Події на дату {query_date} не знайдені."
        )
    else:
        events_str = "\n".join(
            [
                f"{event.start_time} - {event.end_time}: {event.title}"
                for event in events
            ]
        )
        await update.message.reply_text(
            f"Знайдено {len(events)} подій на дату {query_date}:\n\n{events_str}"
        )


application = Application.builder().token(TELEGRAM_API_KEY).build()

application.add_handler(CommandHandler("start", start))
application.add_handler(
    MessageHandler(filters.Regex(r"^\s*\d{2}\.\d{2}\.\d{4}\s*$"), select_request)
)
