
import os
from urllib.parse import quote

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задан BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

applications = {}

OWNER = "coinshop777"


def make_menu():
    keyboard = InlineKeyboardMarkup(row_width=1)

    keyboard.add(
        InlineKeyboardButton(
            "🛒 ТОВАРЫ",
            url="https://metro-shop-24-7.onrender.com/"
        ),
        InlineKeyboardButton(
            "👤 СВЯЗЬ С ВЛАДЕЛЬЦЕМ",
            url="https://t.me/coinshop777"
        ),
        InlineKeyboardButton(
            "🆘 ПОДДЕРЖКА",
            url="https://t.me/coinshop777?text=" +
            quote("Здравствуйте, опишите проблему")
        ),
        InlineKeyboardButton(
            "🏪 ТЕЛЕГРАММ МАГАЗИН",
            url="https://t.me/br_moneyShop"
        ),
        InlineKeyboardButton(
            "🤝 СОТРУДНИЧЕСТВО",
            callback_data="cooperation"
        )
    )
    return keyboard


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🪙 COINSHOP | BLACK RUSSIA\n\n"
        "Добро пожаловать! Выберите нужный раздел:",
        reply_markup=make_menu()
    )


@bot.callback_query_handler(func=lambda call: call.data == "cooperation")
def cooperation(call):
    applications[call.from_user.id] = {
        "step": 0,
        "answers": []
    }

    bot.answer_callback_query(call.id)
    bot.send_message(
        call.message.chat.id,
        "🤝 Заявка на сотрудничество\n\n"
        "Вопрос 1/3:\nКакой у вас опыт? (от 0 до 10)"
    )


@bot.message_handler(
    func=lambda message: message.from_user.id in applications
)
def application_answer(message):
    user_id = message.from_user.id
    app = applications[user_id]
    step = app["step"]

    app["answers"].append(message.text)
    app["step"] += 1

    questions = [
        "Сколько времени готовы уделять сотрудничеству?",
        "Почему хотите сотрудничать с магазином?"
    ]

    if app["step"] < 3:
        bot.send_message(
            message.chat.id,
            f"Вопрос {app['step'] + 1}/3:\n{questions[step]}"
        )
    else:
        text = (
            "🤝 Новая заявка на сотрудничество\n\n"
            f"Опыт: {app['answers'][0]}\n"
            f"Время: {app['answers'][1]}\n"
            f"Причина: {app['answers'][2]}"
        )

        bot.send_message(
            message.chat.id,
            "✅ Анкета заполнена! Заявка отправлена владельцу."
        )

        bot.send_message(
            f"@{OWNER}",
            text
        )

        del applications[user_id]


print("CoinShop bot started")
bot.infinity_polling()

