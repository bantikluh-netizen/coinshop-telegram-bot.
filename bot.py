
import os
from urllib.parse import quote

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

def make_menu():
    keyboard = InlineKeyboardMarkup(row_width=1)

    keyboard.add(
        InlineKeyboardButton("🛒 ТОВАРЫ", url="https://metro-shop-24-7.onrender.com/"),
        InlineKeyboardButton("👤 СВЯЗЬ С ВЛАДЕЛЬЦЕМ", url="https://t.me/coinshop777"),
        InlineKeyboardButton(
            "🆘 ПОДДЕРЖКА",
            url="https://t.me/coinshop777?text=" + quote("Здравствуйте, опишите проблему")
        ),
        InlineKeyboardButton("🏪 ТЕЛЕГРАММ МАГАЗИН", url="https://t.me/br_moneyShop"),
        InlineKeyboardButton(
            "🤝 СОТРУДНИЧЕСТВО",
            url="https://t.me/coinshop777?text=" + quote(
                "Доброго времени суток! Хочу подать Заявку на Сотрудничество с магазином!\n"
                "Возраст:\n"
                "Опыт в сфере 0/10:\n"
                "График работы:"
            )
        )
    )
    return keyboard

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🪙 COINSHOP | BLACK RUSSIA\n\nДобро пожаловать! Выберите нужный раздел:",
        reply_markup=make_menu()
    )

print("CoinShop bot started")
bot.infinity_polling()

