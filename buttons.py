from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

tillar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="UZ"), KeyboardButton(text="RU"),KeyboardButton(text="ENG")]
],resize_keyboard=True)

UZ=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🛒Taomlarni qo'shish"),KeyboardButton(text="📃Taomlar ro'yxati")],
    [KeyboardButton(text="🎚Taomlar baxolari"), KeyboardButton(text="📍Lokatsiyamiz")],
    [KeyboardButton(text="📞Telefon raqam qoldirish",request_contact=True),KeyboardButton(text="🔙Orqaga")],
],resize_keyboard=True)

Taomlar_royxati1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Osh"), KeyboardButton(text="Norin")],
    [KeyboardButton(text="Manti"), KeyboardButton(text="Somsa")],
    [KeyboardButton(text="Xonim"), KeyboardButton(text="Lag'mon")],
    [KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)



Taomlarni_qoshish1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Osh➕"), KeyboardButton(text="Norin➕")],
    [KeyboardButton(text="Manti➕"), KeyboardButton(text="Somsa➕")],
    [KeyboardButton(text="Xonim➕"), KeyboardButton(text="Lag'mon➕")],
    [KeyboardButton(text="🔙Orqaga")],
],resize_keyboard=True)

Osh1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="200 000"),KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)

Norin1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="75 000"),KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)

Manti1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="5 000"),KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)

Xonim1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="7 000"),KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)

Lagmon1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="30 000"),KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)

Somsa1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="12 000"),KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)



Taomlar_baxolari1=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Osh(⭐⭐⭐⭐⭐)"), KeyboardButton(text="Norin(⭐⭐⭐⭐⭐)")],
    [KeyboardButton(text="Manti(⭐⭐⭐⭐⭐)"), KeyboardButton(text="Somsa(⭐⭐⭐⭐⭐)")],
    [KeyboardButton(text="Xonim(⭐⭐⭐⭐⭐)"), KeyboardButton(text="Lag'mon(⭐⭐⭐⭐⭐)")],
    [KeyboardButton(text="🔙Orqaga")],
], resize_keyboard=True)




RU=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🛒Добавить блюда"),KeyboardButton(text="📃Список блюд")],
    [KeyboardButton(text="🎚Цены на блюда"), KeyboardButton(text="📍Наше местоположение")],
    [KeyboardButton(text="📞Оставить номер телефона",request_contact=True),KeyboardButton(text="🔙Назад")],
],resize_keyboard=True)

Taomlar_royxati2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Плов"), KeyboardButton(text="Нарын")],
    [KeyboardButton(text="Манты"), KeyboardButton(text="Самса")],
    [KeyboardButton(text="Ханум"), KeyboardButton(text="Лагман")],
    [KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)

Taomlarni_qoshish2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Плов➕"), KeyboardButton(text="Нарын➕")],
    [KeyboardButton(text="Манты➕"), KeyboardButton(text="Самса➕")],
    [KeyboardButton(text="Ханум➕"), KeyboardButton(text="Лагман➕")],
    [KeyboardButton(text="🔙Назад")],
],resize_keyboard=True)

Osh2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="200 000"),KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)

Norin2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="75 000"),KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)

Manti2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="5 000"),KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)

Xonim2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="7 000"),KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)

Lagmon2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="30 000"),KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)

Somsa2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="12 000"),KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)

Taomlar_baxolari2=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Плов(⭐️⭐️⭐️⭐️⭐️)"), KeyboardButton(text="Нарын(⭐️⭐️⭐️⭐️⭐️)")],
    [KeyboardButton(text="Манты(⭐️⭐️⭐️⭐️⭐️)"), KeyboardButton(text="Самса(⭐️⭐️⭐️⭐️⭐️)")],
    [KeyboardButton(text="Ханум(⭐️⭐️⭐️⭐️⭐️)"), KeyboardButton(text="Лагман(⭐️⭐️⭐️⭐️⭐️)")],
    [KeyboardButton(text="🔙Назад")],
], resize_keyboard=True)



ENG=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🛒Add dishes"),KeyboardButton(text="📃Dish list")],
    [KeyboardButton(text="🎚Dish prices"), KeyboardButton(text="📍Our location")],
    [KeyboardButton(text="📞Leave phone number",request_contact=True),KeyboardButton(text="🔙Back")],
],resize_keyboard=True)

Taomlar_royxati3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Plov"), KeyboardButton(text="Norin")],
    [KeyboardButton(text="Manti"), KeyboardButton(text="Samsa")],
    [KeyboardButton(text="Khanum"), KeyboardButton(text="Lagman")],
    [KeyboardButton(text="🔙Back")],
], resize_keyboard=True)

Taomlarni_qoshish3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Plov➕"), KeyboardButton(text="Norin➕")],
    [KeyboardButton(text="Manti➕"), KeyboardButton(text="Samsa➕")],
    [KeyboardButton(text="Khanum➕"), KeyboardButton(text="Lagman➕")],
    [KeyboardButton(text="🔙Back")],
],resize_keyboard=True)

Osh3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="200 000"),KeyboardButton(text="🔙Back")],
], resize_keyboard=True)

Norin3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="75 000"),KeyboardButton(text="🔙Back")],
], resize_keyboard=True)

Manti3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="5 000"),KeyboardButton(text="🔙Back")],
], resize_keyboard=True)

Xonim3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="7 000"),KeyboardButton(text="🔙Back")],
], resize_keyboard=True)

Lagmon3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="30 000"),KeyboardButton(text="🔙Back")],
], resize_keyboard=True)

Somsa3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="12 000"),KeyboardButton(text="🔙Back")],
], resize_keyboard=True)

Taomlar_baxolari3=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Plov(⭐️⭐️⭐️⭐️⭐️)"), KeyboardButton(text="Norin(⭐️⭐️⭐️⭐️⭐️)")],
    [KeyboardButton(text="Manti(⭐️⭐️⭐️⭐️⭐️)"), KeyboardButton(text="Samsa(⭐️⭐️⭐️⭐️⭐️)")],
    [KeyboardButton(text="Khanum(⭐️⭐️⭐️⭐️⭐️)"), KeyboardButton(text="Lagman(⭐️⭐️⭐️⭐️⭐️)")],
    [KeyboardButton(text="🔙Back")],
], resize_keyboard=True)