from asyncio import sleep
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram import types
from config import RYB_COUNT
import keyboards
import database
from calculator import back
import texts


class CountQuest(StatesGroup):
    get_dig0 = State()
    get_dig1 = State()
    get_dig2 = State()
    get_dig3 = State()
    get_dig4 = State()
    get_dig5 = State()
    get_dig6 = State()
    get_dig7 = State()
    get_dig8 = State()
    get_dig9 = State()
    verdict = State()




async def ryb_count(call):
    await call.message.answer(texts.begin_count, parse_mode='HTML')

    await sleep(0.5)
    
    await call.message.answer('''✅Я буду показывать тебе цифру, а ты напиши словами как она называется.\n
    <tg-spoiler>Пример: 5 - "пудовичок". Так и пишешь!</tg-spoiler>''', parse_mode='HTML')
    await call.answer()
    
    await sleep(0.5)

    await call.message.answer('0: ')
    await call.answer()
    await CountQuest.get_dig0.set()


async def get_dig_0(message: types.Message, state: FSMContext):
    user = database.add_user(message.from_user.id)
    
    if message.text.lower() in RYB_COUNT[0]:
        await message.answer('✅МолодецЪ', parse_mode='HTML')
    else:
        await message.answer('⛔️НЕПРАВИЛЬНО!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 1: ')
    await state.update_data(nul=message.text)
    await CountQuest.get_dig1.set()


async def get_dig_1(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[1]:
        await message.answer('✅Ой как круто-то!', parse_mode='HTML')
    else:
        await message.answer('❌НЕПРАВИЛЬНО!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer(f'Теперь 2: ')
    await state.update_data(one=message.text)
    await CountQuest.get_dig2.set()


async def get_dig_2(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[2]:
        await message.answer('💯МолодецЪ! Хорошо пошло!', parse_mode='HTML')
    else:
        await message.answer('❌НЕПРАВИЛЬНО!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 3: ')
    await state.update_data(two=message.text)
    await CountQuest.get_dig3.set()


async def get_dig_3(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[3]:
        await message.answer('✅МолодецЪ!! Давай дальше!👍', parse_mode='HTML')
    else:
        await message.answer('❌НЕПРАВИЛЬНО!\n\n 🧠НЕ тупи!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 4: ')
    await state.update_data(three=message.text)
    await CountQuest.get_dig4.set()


async def get_dig_4(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[4]:
        await message.answer('👍МолодецЪ! Ну ты даёшь!', parse_mode='HTML')
    else:
        await message.answer('🚫НЕПРАВИЛЬНО! Поднажми!⚡️', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 5: ')
    await state.update_data(four=message.text)
    await CountQuest.get_dig5.set()


async def get_dig_5(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[5]:
        await message.answer('👍МолодецЪ! Уже половина!', parse_mode='HTML')
    else:
        await message.answer('Промах!👎', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 6: ')
    await state.update_data(five=message.text)
    await CountQuest.get_dig6.set()


async def get_dig_6(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[6]:
        await message.answer('🔥МолодецЪ! ТакЪ держать!', parse_mode='HTML')
    else:
        await message.answer('😱Это фиаско, братан!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 7: ')
    await state.update_data(six=message.text)
    await CountQuest.get_dig7.set()


async def get_dig_7(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[7]:
        await message.answer('⭐️МолодецЪ! Совсем немножко осталось!🔥\n\n ⚡️Не затупи!', parse_mode='HTML')
    else:
        await message.answer('Что ты тупиш?!👎\n\n 💥Поднажми!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 8: ')
    await state.update_data(seven=message.text)
    await CountQuest.get_dig8.set()


async def get_dig_8(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[8]:
        await message.answer(f'🔥🔥Продолжай в том же духе - {message.from_user.first_name}!!\n\n 👍Я в тебя верю!', parse_mode='HTML')
    else:
        await message.answer('🫵Ну хоть сейчас соберись!\n\n 💥НАПРЯГИ УЖЕ ИЗВИЛИНЫ!🧠', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 9: ')
    await state.update_data(eight=message.text)
    await CountQuest.get_dig9.set()


async def get_dig_9(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[9]:
        await message.answer('✅Последний рубежЪ!!⚔️ Не посрами!!🛡', parse_mode='HTML')
    else:
        await message.answer('🤨Извилины напряги - а не что другое!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await message.answer('Теперь 10: ')
    await state.update_data(nine=message.text)
    await CountQuest.verdict.set()


async def verdict(message: types.Message, state: FSMContext):
    if message.text.lower() in RYB_COUNT[10]:
        await message.answer('💥ООО как ФЕЕРИЧНО!\n\n ✅ФИНИШЪ!!!!', parse_mode='HTML')
    else:
        await message.answer('☹️Блин!', parse_mode='HTML')
        database.err_user(message.from_user.id)
    await state.update_data(ten=message.text)
    err_count = int(database.check_err(message.from_user.id)[0])
    
    await sleep(0.5)

    if err_count <= 1:
        with open('Media/Pictures/zajim.jpg', 'rb') as img:
            await message.answer_photo(img, f'{message.from_user.first_name}!\n\n{texts.res1}', reply_markup=keyboards.inl_back)
    elif err_count <= 5:
        with open('Media/Pictures/rus1.jpg', 'rb') as img:
            await message.answer_photo(img, f'{message.from_user.first_name}!\n\n {texts.res2}', reply_markup=keyboards.inl_back)
    else:
        with open('Media/Pictures/jasher2.jpeg', 'rb') as img:
            await message.answer_photo(img, f'{message.from_user.first_name}!\n\n{texts.res3}', reply_markup=keyboards.inl_back)
    database.clear(message.from_user.id)
    await state.finish()
