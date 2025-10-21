
from aiogram import Bot, Dispatcher, executor, types
import asyncio
import logging
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram import Bot, Dispatcher, executor, types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram import types
from config import TOKEN
import admin
import keyboards
import count
import texts
import calculator


API = TOKEN
bot = Bot(token=API)
dp = Dispatcher(bot, storage=MemoryStorage())


@dp.message_handler(commands=['start'])
async def all_starting(message: types.Message):
    username = message.from_user.first_name
    await message.answer(f'👋Здрав будь, {username}!', parse_mode='HTML')

    await asyncio.sleep(0.5)
    
    with open('Media/Pictures/vs_jasher.jpg', 'rb') as img:
        await message.answer_photo(img, f'{texts.buttons}', parse_mode='HTML', reply_markup=keyboards.main_kb)


@dp.message_handler(commands=['help'])
async def helping(message: types.Message):
    await message.answer('Таблетки кончились, санитары в отпуске.')


dp.message_handler(commands=['admin'])(admin.admin)
dp.callback_query_handler(text='quantity')(admin.get_quantity)
dp.callback_query_handler(text='lst')(admin.get_list)
dp.callback_query_handler(text='back_to')(admin.back_to)
dp.callback_query_handler(text='mailing')(admin.mailing)
dp.message_handler(state=admin.Mailing.step1)(admin.mailing1)
dp.message_handler(content_types=types.ContentTypes.ANY, state=admin.Mailing.step2)(admin.mailing2)


dp.callback_query_handler(text='back')(calculator.back)
dp.callback_query_handler(text='Shiz count')(count.ryb_count)
dp.message_handler(state=count.CountQuest.get_dig0)(count.get_dig_0)
dp.message_handler(state=count.CountQuest.get_dig1)(count.get_dig_1)
dp.message_handler(state=count.CountQuest.get_dig2)(count.get_dig_2)
dp.message_handler(state=count.CountQuest.get_dig3)(count.get_dig_3)
dp.message_handler(state=count.CountQuest.get_dig4)(count.get_dig_4)
dp.message_handler(state=count.CountQuest.get_dig5)(count.get_dig_5)
dp.message_handler(state=count.CountQuest.get_dig6)(count.get_dig_6)
dp.message_handler(state=count.CountQuest.get_dig7)(count.get_dig_7)
dp.message_handler(state=count.CountQuest.get_dig8)(count.get_dig_8)
dp.message_handler(state=count.CountQuest.get_dig9)(count.get_dig_9)
dp.message_handler(state=count.CountQuest.verdict)(count.verdict)

dp.callback_query_handler(text='Shiz calc')(calculator.calculator)
dp.message_handler(state=calculator.Calculate.digit)(calculator.digit)


if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
