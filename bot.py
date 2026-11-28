import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

# Bot tokeningizni shu yerga yozasiz
BOT_TOKEN = "SIZNING_BOT_TOKENINGIZ"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Foydalanuvchi qaysi qadamda ekanligini va ma'lumotlarini saqlash uchun oddiy lug'atlar
user_steps = {}
users_db = {}

@dp.message(CommandStart())
async def cmd_start(message: Message):
    user_id = message.from_user.id
    # Foydalanuvchini boshlang'ich qadamga qo'yamiz
    user_steps[user_id] = "waiting_for_name"
    
    await message.answer(
        "Assalomu alaykum! **Akfa Pro** botiga xush kelibsiz.\nRo'yxatdan o'tish uchun ismingizni kiriting:",
        reply_markup=ReplyKeyboardRemove()
    )

@dp.message()
async def handle_all_messages(message: Message):
    user_id = message.from_user.id
    current_step = user_steps.get(user_id)
    
    # 1-qadam: Ismni kutish
    if current_step == "waiting_for_name":
        users_db[user_id] = {"name": message.text}
        user_steps[user_id] = "waiting_for_phone"
        
        phone_keyboard = ReplyKeyboardMarkup(
            keyboard=[[KeyboardButton(text="📱 Telefon raqamni yuborish", request_contact=True)]],
            resize_keyboard=True
        )
        await message.answer(
            f"Rahmat, {message.text}! Endi telefon raqamingizni yuboring:",
            reply_markup=phone_keyboard
        )
        
    # 2-qadam: Telefon raqamni kutish
    elif current_step == "waiting_for_phone":
        phone = message.contact.phone_number if message.contact else message.text
        users_db[user_id]["phone"] = phone
        user_steps[user_id] = "registered"
        
        main_menu = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="🪟 Rom hisoblash")],
                [KeyboardButton(text="📞 Usta bilan bog'lanish")]
            ],
            resize_keyboard=True
        )
        await message.answer(
            f"✅ Tabriklaymiz, {users_db[user_id]['name']}! Muvaffaqiyatli ro'yxatdan o'tdingiz.",
            reply_markup=main_menu
        )
        
    else:
        await message.answer("Kerakli bo'limni tanlang yoki /start buyrug'ini bosing.")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())