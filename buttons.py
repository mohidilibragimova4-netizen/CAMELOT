from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📘 IELTS haqida")],
        [KeyboardButton(text="📚 Kurslar"), KeyboardButton(text="💰 Narxlar")],
        [KeyboardButton(text="📝 Ro‘yxatdan o‘tish")],
        [KeyboardButton(text="📞 Aloqa"), KeyboardButton(text="🏢Markaz haqida malumot")]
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
