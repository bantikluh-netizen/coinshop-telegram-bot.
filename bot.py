
import os
from urllib.parse import quote

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

OWNER = "coinshop777"


def make_menu():
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton(
            "🛒 Купить вирты",
            url="https://t.me/br_virtuals"
        ),
        InlineKeyboardButton(
            "⭐ Отзывы",
            url="https://t.me/blackmoney72"
        ),
        InlineKeyboardButton(
            "🆘 Поддержка",
            url="https://t.me/coinshop777"
        ),
        InlineKeyboardButton(
            "📖 Как приобрести товар",
            callback_data="instruction"
        ),
        InlineKeyboardButton(
            "💰 Прайс-лист",
            url="https://t.me/br_virtuals"
        ),
        InlineKeyboardButton(
            "🌍 Покупка из другой страны",
            url="https://t.me/coinshop777?text=" + quote(
                "Здравствуйте, хочу приобрести Вирты но оплатить не могу т.к нахожусь в другой стране имею другую валюту подскажите пожалуйста"
            )
        ),
        InlineKeyboardButton(
            "📦 Статус заказа",
            callback_data="order_status"
        )
    )

    return keyboard


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🪙 COINSHOP | BLACK RUSSIA\n\n"
        "Добро пожаловать!\n"
        "Выберите нужный раздел:",
        reply_markup=make_menu()
    )


@bot.callback_query_handler(func=lambda call: call.data == "instruction")
def instruction(call):
    bot.answer_callback_query(call.id)

    bot.send_message(
        call.message.chat.id,
        "📖 КАК ПРИОБРЕСТИ ТОВАР?\n\n"
        "1. Нажмите кнопку «Магазин».\n"
        "2. Снизу будет ссылка на бота.\n"
        "3. Перейдите по ссылке в бот.\n"
        "4. Если что-то непонятно, обратитесь в поддержку.\n\n"
        "🆘 Поддержка: @coinshop777"
    )


@bot.callback_query_handler(func=lambda call: call.data == "order_status")
def order_status(call):
    bot.answer_callback_query(call.id)

    bot.send_message(
        call.message.chat.id,
        "📦 ЗАКАЗ В ОБРАБОТКЕ"
    )


print("CoinShop bot started")
bot.infinity_polling()

