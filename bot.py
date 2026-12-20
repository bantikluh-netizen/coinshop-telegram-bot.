
import os
from urllib.parse import quote

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

SHOP = "https://metro-shop-24-7.onrender.com/?utm_source=chatgpt.com"
OWNER = "coinshop777"

def make_menu():
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(
        InlineKeyboardButton("💳 Как оплатить?", callback_data="pay"),
        InlineKeyboardButton("🛒 Как купить товар?", callback_data="buy"),
        InlineKeyboardButton("🆘 Поддержка", url=f"https://t.me/{OWNER}"),
        InlineKeyboardButton("🤝 Сотрудничество", callback_data="coop")
    )
    return keyboard

def shop_button():
    keyboard = InlineKeyboardMarkup()
    keyboard.add(InlineKeyboardButton("🛍 Открыть магазин", url=SHOP))
    return keyboard

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🪙 COINSHOP | BLACK RUSSIA\n\nДобро пожаловать! Выберите раздел:",
        reply_markup=make_menu()
    )

@bot.callback_query_handler(func=lambda call: True)
def callbacks(call):
    if call.data == "pay":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "💳 Как оплатить?\n\n"
            "1. Нажмите на магазин.\n"
            "2. Выберите нужные товары.\n"
            "3. Заполните таблицы.\n"
            "4. Вас перенаправит к владельцу.",
            reply_markup=shop_button()
        )

    elif call.data == "buy":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "🛒 Как купить товар?\n\n"
            "1. Нажмите «Открыть магазин».\n"
            "2. Выберите нужные товары.\n"
            "3. Заполните таблицы.\n"
            "4. Выберите сумму.\n"
            "5. Дальше следуйте инструкциям магазина.",
            reply_markup=shop_button()
        )

    elif call.data == "coop":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "🤝 Сотрудничество\n\n"
            "Ответьте на вопросы по очереди.\n"
            "Не отправляйте личные данные незнакомым людям.\n\n"
            "1/2. Какой у вас опыт (от 0 до 10)?"
        )
        bot.register_next_step_handler(call.message, get_experience)

def get_experience(message):
    bot.send_message(
        message.chat.id,
        "2/2. Сколько времени готовы уделять сотрудничеству?"
    )
    bot.register_next_step_handler(message, finish_coop, message.text)

def finish_coop(message, experience):
    text = (
        "🤝 Новая заявка на сотрудничество\n\n"
        f"Опыт: {experience}\n"
        f"Время: {message.text}"
    )
    bot.send_message(f"@{OWNER}", text)
    bot.send_message(message.chat.id, "✅ Заявка отправлена!")

print("CoinShop bot started")
bot.infinity_polling()

