from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram import types
from config import RYB_COUNT, CNT, DCG, MSG
import time
import texts
import keyboards
import math
import random


class Calculate(StatesGroup):
    digit = State()


async def calculator(call):
    await call.message.answer('👇Напиши мне число: ', parse_mode='HTML')
    await call.answer()
    await Calculate.digit.set()


async def digit(message, state):
    if message.text[0] == '-':
        await message.answer('❌А отрицательных чисел в приРОДе не бывает!', reply_markup=keyboards.inl_back)
    if message.text.isalpha():
        await message.answer('📢Я просил ЧИСЛО! Начинай сначала!', parse_mode='HTML', reply_markup=keyboards.inl_back)
    if '.' in message.text or ',' in message.text or '/' in message.text:
        await message.answer('❌А никаких дробей в приРОДе не существует!\n ИХ 👽РЕПТИЛОИДЫ придумали!', parse_mode='HTML', reply_markup=keyboards.inl_back)
    if message.text.isdigit():
        await state.update_data(dig=message.text)
        data = await state.get_data()

        n = int(data['dig'])

        if n < 0:
            await message.answer('❌А отрицательных чисел в приРОДе не бывает!', reply_markup=keyboards.inl_back)

        if n == 0:
            await message.answer('нОль!', reply_markup=keyboards.inl_back)

        if n >= 10000:
            await message.answer('❌А больше Древние русы и не считали!', reply_markup=keyboards.inl_back)

        if n > 0 and n <= 10:
            await message.answer(f'{CNT[n - 1]}', reply_markup=keyboards.inl_back)

        if n >= 11 and n <= 19:
            await message.answer(f'{CNT[9]} да {CNT[n % 10 - 1]}', reply_markup=keyboards.inl_back)

        if n > 19 and n <= 99:
            await message.answer(f'{CNT[n // 10 - 1]} {DCG[0]} да {CNT[n % 10 - 1]}' if n %
                                 10 != 0 else f'{CNT[n // 10 - 1]} {DCG[0]}', reply_markup=keyboards.inl_back)

        if n > 99 and n <= 999:
            s = str(n)
            mes = f'{CNT[int(s[0]) - 1]} {DCG[1]}'
            if int(s[1]) != 0:
                mes += f' {CNT[int(s[1]) - 1]} {DCG[0]}'
            if int(s[2]) != 0:
                mes += f' да {CNT[int(s[2]) - 1]}'
            await message.answer(mes, reply_markup=keyboards.inl_back)

        if n >= 1000 and n <= 9999:
            s = str(n)
            mes = f'{CNT[int(s[0]) - 1]} {DCG[2]}'
            if int(s[1]) != 0:
                mes += f' {CNT[int(s[1]) - 1]} {DCG[1]}'
            if int(s[2]) != 0:
                mes += f' {CNT[int(s[2]) - 1]} {DCG[0]}'
            if int(s[3]) != 0:
                mes += f' да {CNT[int(s[3]) - 1]}'
            await message.answer(mes, reply_markup=keyboards.inl_back)

    await state.finish()


async def back(call):
    with open('Media/Pictures/double.jpg', 'rb') as img:
        await call.answer(random.choice(MSG), show_alert=True)
        await call.message.answer_photo(img, texts.buttons, parse_mode='HTML', reply_markup=keyboards.main_kb)
        await call.answer()
