from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

main_kb = InlineKeyboardMarkup()
button1 = KeyboardButton(text='✅Счет Древних Русов',
                         callback_data='Shiz count')
button2 = KeyboardButton(text='🧮Калькулятор', callback_data='Shiz calc')
main_kb.add(button1, button2)

inl_back = InlineKeyboardMarkup()
back = InlineKeyboardButton(text='👈Назад', callback_data='back')
inl_back.add(back)

admin_panel = InlineKeyboardMarkup()
quantity = KeyboardButton(text='Количество\nгостей', callback_data='quantity')
spisok = KeyboardButton(text='Список', callback_data='lst')
back_to = KeyboardButton(text='Назад', callback_data='back_to')
mailing = KeyboardButton(text='Рассылка', callback_data='mailing')
admin_panel.add(mailing, quantity, spisok, back_to)
