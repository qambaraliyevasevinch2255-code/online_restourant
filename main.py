import asyncio,os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.fsm.state import StatesGroup,State
from aiogram.fsm.storage.memory import MemoryStorage
from buttons import tillar, UZ, RU, ENG, Taomlarni_qoshish1, Taomlar_royxati1, Osh1, Norin1,Manti1,Somsa1,Xonim1,Lagmon1,Taomlar_baxolari1,Taomlarni_qoshish2, Taomlar_royxati2, Osh2, Norin2,Manti2,Somsa2,Xonim2,Lagmon2,Taomlar_baxolari2,Taomlarni_qoshish3, Taomlar_royxati3, Osh3, Norin3,Manti3,Somsa3,Xonim3,Lagmon3,Taomlar_baxolari3
class MenuState(StatesGroup):
    main=State()
    chefs=State()
load_dotenv()

TOKEN =os.getenv("BOT_TOKEN")

dp = Dispatcher(storage=MemoryStorage())

async def push_menu(state:FSMContext,text:str,markup):
    data=await state.get_data()
    history=data.get("history",[])
    history.append((text,markup))
    await state.update_data(history=history)

# Command handler

@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Salom! Tilni tanlang.",reply_markup=tillar)

@dp.message(F.text=="UZ")
async def choose_languz_handler(message: Message,state: FSMContext) -> None:
    await push_menu(state,"Ortga", UZ)
    await message.answer("Ortga.", reply_markup=UZ)


@dp.message(F.text=="RU")
async def choose_langru_handler(message: Message) -> None:
    await message.answer("Язык выбран.",reply_markup=RU)

@dp.message(F.text=="ENG")
async def choose_langeng_handler(message: Message) -> None:
    await message.answer("Language selected.",reply_markup=ENG)


@dp.message(F.text=="📍Lokatsiyamiz")
async def send_location(message: Message) -> None:
    await message.answer("Bizning lakatsiyamiz.")
    await message.answer_location(40.51212808726403, 68.76988049140408)

@dp.message(F.text=="🛒Taomlarni qo'shish")
async def malumot_first(message: Message,state:FSMContext) -> None:
    await push_menu(state,"Taomlarni qo'shish",Taomlarni_qoshish1)
    await message.answer("""Ushbu bo‘lim orqali yangi taomlarni qo‘shishingiz mumkin.
     Taom nomi, tarkibi, narxi va rasmini kiritish imkoniyati mavjud.""",reply_markup=Taomlarni_qoshish1)

@dp.message(F.text=="Osh➕")
async def first_osh(message: Message,state:FSMContext) -> None:
    await push_menu(state,"Kilosi",Osh1)
    await message.answer("Kilosi",reply_markup=Osh1)

@dp.message(F.text=="Lag'mon➕")
async def first_lagmon(message: Message,state:FSMContext) -> None:
    await push_menu(state, "Portsiyasi", Lagmon1)
    await message.answer("Portsiyasi",reply_markup=Lagmon1)

@dp.message(F.text=="Norin➕")
async def first_norin(message: Message,state:FSMContext) -> None:
    await push_menu(state,"Kilosi",Norin1)
    await message.answer("Kilosi",reply_markup=Norin1)

@dp.message(F.text=="Manti➕")
async def first_manti(message: Message,state:FSMContext) -> None:
    await push_menu(state,"Donasi",Manti1)
    await message.answer("Donasi",reply_markup=Manti1)

@dp.message(F.text=="Somsa➕")
async def first_somsa(message: Message,state:FSMContext) -> None:
    await push_menu(state,"Donasi",Somsa1)
    await message.answer("Donasi",reply_markup=Somsa1)

@dp.message(F.text=="Xonim➕")
async def first_xonim(message: Message,state:FSMContext) -> None:
    await push_menu(state,"Donasi",Xonim1)
    await message.answer("Donasi",reply_markup=Xonim1)

@dp.message(F.text=="📃Taomlar ro'yxati")
async def malumot_second(message: Message,state:FSMContext) -> None:
    await push_menu(state, "Taomlar ro'yxati",Taomlar_royxati1)
    await message.answer("""Bu yerda mavjud barcha taomlar ro‘yxatini ko‘rishingiz mumkin.""",reply_markup=Taomlar_royxati1)

@dp.message(F.text=="Taomlar baxolari")
async def malumot2_second2(message: Message,state:FSMContext) -> None:
    await push_menu(state, "Taomlar baxolari",Taomlar_royxati1)
    await message.answer("""Bu yerda mavjud barcha taomlar baxolarini ko‘rishingiz mumkin.""",reply_markup=Taomlar_baxolari1)

@dp.message(F.text=="📍Наше местоположение")
async def send_location_ru(message: Message) -> None:
    await message.answer("Наше местоположение.")
    await message.answer_location(40.51212808726403, 68.76988049140408)

@dp.message(F.text=="🛒Добавить блюда")
async def malumot_first_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Добавить блюда", Taomlarni_qoshish2)
    await message.answer(
        """В этом разделе вы можете добавить новые блюда.
Название блюда, состав, цена и изображение.""",
        reply_markup=Taomlarni_qoshish2
    )

@dp.message(F.text=="Плов➕")
async def first_osh_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "По весу", Osh2)
    await message.answer("По весу", reply_markup=Osh2)

@dp.message(F.text=="Лагман➕")
async def first_lagmon_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Порция", Lagmon2)
    await message.answer("Порция", reply_markup=Lagmon2)

@dp.message(F.text=="Нарын➕")
async def first_norin_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "По весу", Norin2)
    await message.answer("По весу", reply_markup=Norin2)

@dp.message(F.text=="Манты➕")
async def first_manti_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "За штуку", Manti2)
    await message.answer("За штуку", reply_markup=Manti2)

@dp.message(F.text=="Самса➕")
async def first_somsa_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "За штуку", Somsa2)
    await message.answer("За штуку", reply_markup=Somsa2)

@dp.message(F.text=="Ханум➕")
async def first_xonim_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "За штуку", Xonim2)
    await message.answer("За штуку", reply_markup=Xonim2)

@dp.message(F.text=="📃Список блюд")
async def malumot_second_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Список блюд", Taomlar_royxati2)
    await message.answer(
        "Здесь вы можете увидеть список всех доступных блюд.",
        reply_markup=Taomlar_royxati2
    )

@dp.message(F.text=="🎚Цены на блюда")
async def malumot2_second2_ru(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Цены на блюда", Taomlar_baxolari2)
    await message.answer(
        "Здесь вы можете посмотреть цены на все блюда.",
        reply_markup=Taomlar_baxolari2)

@dp.message(F.text=="📍Our location")
async def send_location_en(message: Message) -> None:
    await message.answer("Our location.")
    await message.answer_location(40.51212808726403, 68.76988049140408)

@dp.message(F.text=="🛒Add dishes")
async def malumot_first_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Add dishes", Taomlarni_qoshish3)
    await message.answer(
        """In this section, you can add new dishes.
You can enter the dish name, ingredients, price, and image.""",
        reply_markup=Taomlarni_qoshish3
    )

@dp.message(F.text=="Plov➕")
async def first_osh_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "By weight", Osh3)
    await message.answer("By weight", reply_markup=Osh3)

@dp.message(F.text=="Lagman➕")
async def first_lagmon_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Portion", Lagmon3)
    await message.answer("Portion", reply_markup=Lagmon3)

@dp.message(F.text=="Norin➕")
async def first_norin_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "By weight", Norin3)
    await message.answer("By weight", reply_markup=Norin3)

@dp.message(F.text=="Manti➕")
async def first_manti_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Per piece", Manti3)
    await message.answer("Per piece", reply_markup=Manti3)

@dp.message(F.text=="Samsa➕")
async def first_somsa_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Per piece", Somsa3)
    await message.answer("Per piece", reply_markup=Somsa3)

@dp.message(F.text=="Khanum➕")
async def first_xonim_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Per piece", Xonim3)
    await message.answer("Per piece", reply_markup=Xonim3)

@dp.message(F.text=="📃Dish list")
async def malumot_second_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Dish list", Taomlar_royxati3)
    await message.answer(
        "Here you can see the list of all available dishes.",
        reply_markup=Taomlar_royxati3
    )

@dp.message(F.text=="🎚Dish prices")
async def malumot2_second2_en(message: Message, state: FSMContext) -> None:
    await push_menu(state, "Dish prices", Taomlar_baxolari3)
    await message.answer(
        "Here you can check the prices of all dishes.",
        reply_markup=Taomlar_baxolari3)




@dp.message(F.text.in_(["🔙Orqaga","🔙Назад","🔙Back"]))
async def back_handler(message:Message,state:FSMContext) -> None:
    data=await state.get_data()
    history=data.get("history",[])
    if len(history)<=1:
        await message.answer("Tilni tanlang.",reply_markup=tillar)
        await state.clear()
    history.pop()
    text,markup=history[-1]
    await state.update_data(history=history)
    await message.answer(text,reply_markup=markup)


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
