# import telebot
# from telebot import types
# from pprint import pprint

# TOKEN = "8749279769:AAG8C1yu1OPRsZS4zg5ZJ1IcE_soR1m5sEs"
# bot = telebot.TeleBot(TOKEN)

# @bot.message_handler(commands=["start", "button"])
# def start(message):

#     if message.text == "/start":
#         bot.send_message(message.chat.id, f"Hello, @{message.from_user.username} \n🗄️ Telegram Botga xush kelibsiz\n\n/start - Botni ishga tushurish🤖\n/button - tugmalar bilan ishlash🔁\n\nBiz haqimizda - Biz 2023 yildan beri Telegram bot yaratib kelamiz (hazl), va biz zo'rmiz.😎\nHizmatlar - biz bilan siz quruq qolasiz.💵")
#     elif message.text == "/button":
#         keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True, input_field_placeholder="Matn kiriting")

#         btn1 = types.KeyboardButton("Hello")
#         btn2 = types.KeyboardButton("Help")
#         btn3 = types.KeyboardButton("Share Contact", request_contact=True)
#         btn4 = types.KeyboardButton("Share GEO", request_location=True)
#         btn5 = types.KeyboardButton("Remove Buttons")

#         keyboard.row(btn1, btn2)
#         keyboard.row(btn3, btn4)
#         # keyboard.add(btn1, btn2, btn3, btn4)
#         bot.send_message(message.chat.id, "Tugmalarni bosing ◀️", reply_markup=keyboard)



# if __name__ == "__main__":
#     print('started...')
#     bot.polling()