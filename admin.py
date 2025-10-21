from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram import types
from config import admins
import database
from keyboards import admin_panel, main_kb
import texts

async def admin(message):
    if message.from_user.id in admins:
        await message.answer(texts.admin, parse_mode='HTML', reply_markup=admin_panel)
    else:
        await message.answer('Не лезь сюдЫ!')


async def get_list(call):
    t = ''
    for i in database.get_spisok():
        t += f'{str(i)}\n'

    await call.message.answer(t)
    await call.answer()


async def get_quantity(call):
    await call.message.answer(f'Количество гостей: {database.get_quantity()}')
    await call.answer()


async def back_to(call):
    await call.message.delete()
    with open('Media/Pictures/double.jpg', 'rb') as img:
        await call.answer('Вы вышли из админ-панели!', show_alert=True)
        await call.message.answer_photo(img, texts.buttons, parse_mode='HTML', reply_markup=main_kb)
        await call.answer()


class Mailing(StatesGroup):
    step1 = State()
    step2 = State()

async def mailing(call):
    await call.message.answer('Введите текст сообщения: ')
    await call.answer()
    await Mailing.step1.set()


async def mailing1(message, state):
    await state.update_data(text=message.text)
    await message.answer('Прикрепите картинку в формате .jpg к сообщению или .gif анимацию: ')
    await Mailing.step2.set()


async def mailing2(message, state):
    from main import bot

    await state.update_data(photo=message.photo[-1] if message.photo else None)
    await state.update_data(gif=message.animation if message.animation else None)

    data = await state.get_data()
    spisok = database.get_spisok()

    c = 0
    if data['photo']:
        await data['photo'].download(destination_file='Media/pic.jpg')
        for id in spisok:
            try:
                with open('Media/pic.jpg', 'rb') as photo:
                    await bot.send_photo(id, photo, caption=data['text'])
                c += 1
            except Exception:
                pass
    

    elif data['gif']:
        await data['gif'].download(destination_file='Media/Gif/gif.gif')
        for id in spisok:
            try:
                with open('Media/Gif/gif.gif', 'rb') as gif:
                    await bot.send_animation(id, gif, caption=data['text'])
                c += 1
            except Exception:
                pass


        
    await message.answer(f'Рассылка успешно завершена: {c} / {database.get_quantity()}')
    await state.finish()

