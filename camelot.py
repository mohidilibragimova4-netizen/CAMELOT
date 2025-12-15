import asyncio
import json
import os
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, BotCommand, ReplyKeyboardMarkup, KeyboardButton

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()
ADMIN_ID = 7163235798

FOYD_FAYL = "foydalanuvchi.shaxs"

def load_users():
    if os.path.exists(FOYD_FAYL):
        with open(FOYD_FAYL, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(FOYD_FAYL, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

users = load_users()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📝 Ro‘yxatdan o‘tish")],
        [KeyboardButton(text="📘 IELTS haqida")],
        [KeyboardButton(text="📚 Kurslar"), KeyboardButton(text="💰 Narxlar")],
        [KeyboardButton(text="📞 Aloqa"), KeyboardButton(text="🏢 Markaz haqida")],  # Settings o‘rniga Markaz haqida
    ],
    resize_keyboard=True
)

settings = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📍 Manzil")],
        [KeyboardButton(text="⏰ Dars vaqtlari")],
        [KeyboardButton(text="👨‍🏫 O‘qituvchilar")],
        [KeyboardButton(text="🔙 Orqaga")]
    ],
    resize_keyboard=True
)

levels = ["Beginner", "Elementary", "Intermediate", "Advanced", "CEFR", "IELTS"]

async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Botni ishga tushirish"),
        BotCommand(command="help", description="Yordam"),
        BotCommand(command="info", description="Bo‘limlar ro‘yxati"),
        BotCommand(command="admin", description="Admin panel"),
    ]
    await bot.set_my_commands(commands)



@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        f"👋 Assalomu alaykum, {message.from_user.full_name}!\nCamelot IELTS Center botiga xush kelibsiz 🎓",
        reply_markup=menu
    )

@dp.message(Command("help"))
async def help_handler(message: Message):
    await message.answer(
        "Yordam kerakmi?\nTugmalar orqali bo‘lim tanlang 👇",
        reply_markup=menu
    )

@dp.message(Command("info"))
async def info_handler(message: Message):
    await message.answer(
        "/start – Botni ishga tushirish\n/help – Yordam\n/info – Bo‘limlar ro‘yxati",
        reply_markup=menu
    )

@dp.message(Command("admin"))
async def admin_handler(message: Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Siz admin emassiz!")
        return
    if not users:
        await message.answer("Hozircha foydalanuvchi ma’lumotlari yo‘q.")
        return
    text = "📋 Ro‘yxatdan o‘tganlar:\n\n"
    for u in users.values():
        if u.get("registered"):
            text += f"{u['name']} | {u['phone']} | {u['level']} | Camelot IELTS Center\n"
    await message.answer(text)

@dp.message(F.text)
async def text_handler(msg: Message):
    text = msg.text.strip()
    user_id = str(msg.from_user.id)

    # MENYU TUGMALARI
    if text == "📝 Ro‘yxatdan o‘tish":
        users[user_id] = {"step": "name"}
        save_users(users)
        await msg.answer("1️⃣ Iltimos, ismingizni kiriting:", reply_markup=menu)
        return
    if user_id in users and "step" in users[user_id]:
        step = users[user_id]["step"]
        if step == "name":
            users[user_id]["name"] = text
            users[user_id]["step"] = "phone"
            save_users(users)
            await msg.answer("2️⃣ Endi telefon raqamingizni kiriting:", reply_markup=menu)
            return
        if step == "phone":
            users[user_id]["phone"] = text
            users[user_id]["step"] = "level"
            save_users(users)
            await msg.answer(f"3️⃣ Darajangizni kiriting ({'/'.join(levels)}):", reply_markup=menu)
            return
        if step == "level":
            if text not in levels:
                await msg.answer(f"Iltimos faqat quyidagilardan tanlang: {', '.join(levels)}", reply_markup=menu)
                return
            users[user_id]["level"] = text
            users[user_id]["registered"] = True
            users[user_id].pop("step", None)
            save_users(users)
            await msg.answer(
                f"✅ Siz muvaffaqiyatli ro‘yxatdan o‘tdingiz!\n\n"
                f"Ism: {users[user_id]['name']}\n"
                f"Nomer: {users[user_id]['phone']}\n"
                f"Daraja: {users[user_id]['level']}\n"
                f"Manzil: Camelot IELTS Centerda kutib qolamiz 😊",
                reply_markup=menu
            )
            await msg.bot.send_message(
                chat_id=ADMIN_ID,
                text=f"👤 {msg.from_user.full_name} ro‘yxatdan o‘tdi.\n"
                     f"Ism: {users[user_id]['name']}\n"
                     f"Nomer: {users[user_id]['phone']}\n"
                     f"Daraja: {users[user_id]['level']}\n"
                     f"Manzil: Camelot IELTS Center"
            )
            return

    if text == "📘 IELTS haqida":
        await msg.answer("IELTS — xalqaro ingliz tili imtihoni.\nCamelot IELTS Center sizni yuqori ballga tayyorlaydi.", reply_markup=menu)
        return
    if text == "📚 Kurslar":
        await msg.answer("📚 Mavjud kurslar:\n-IELTS Beginner\n-IELTS Elementry\n-IELTS Intermediate\n-IELTS Advanced\n-IELTS CEFR\n-IELTS", reply_markup=menu)
        return
    if text == "💰 Narxlar":
        await msg.answer("💰 Narxlar:\nBeginner – 400 000 so‘m\nElementary – 500 000 so‘m\nIntermediate – 550 000 so‘m\nAdvanced – 600 000 so‘m", reply_markup=menu)
        return
    if text == "📞 Aloqa":
        await msg.answer("📞 Telefon: +998901234567\n📍 Telegram: @CamelotIELTS", reply_markup=menu)
        return

    # MARKAZ HAQIDA (OLD SETTINGS)
    if text == "🏢 Markaz haqida":
        await msg.answer("Sozlamani tanlang 👇", reply_markup=settings)
        return
    if text == "📍 Manzil":
        await msg.answer("📍 Manzil: Camelot IELTS Center, Guliston shahar, BEELINE kochasining oxirida", reply_markup=settings)
        return
    if text == "⏰ Dars vaqtlari":
        await msg.answer("⏰ Dars vaqtlari:\nToq kunlar: Dushanba, Chorshanba, Juma\nErtalab: 9:00 - 11:00\nKechdan keyin: 14:00 - 16:00\nKech: 17:00 - 19:00\nJuft kunlar: Seshanba, Payshanba, Shanba\nErtalab: 9:00 - 11:00\nKechdan keyin: 14:00 - 16:00\nKech: 17:00 - 19:00", reply_markup=settings)
        return
    if text == "👨‍🏫 O‘qituvchilar":
        await msg.answer("👨‍🏫 Bizning o‘qituvchilar:\n- Baxtiyor Teacher\n- Timur Teacher\n- Zuhur Teacher", reply_markup=settings)
        return
    if text == "🔙 Orqaga":
        await msg.answer("Asosiy menyu 👇", reply_markup=menu)
        return

    await msg.answer("Iltimos, menyudagi tugmalardan foydalaning 👇", reply_markup=menu)

# ===== RUN =====
async def main():
    bot = Bot(token=TOKEN)
    await set_commands(bot)
    print("Camelot IELTS Center bot ishga tushdi 🤖")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
