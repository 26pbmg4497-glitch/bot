import asyncio
import logging
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    Message,
    ReplyKeyboardMarkup,
)

# Токен вашего бота (получить у @BotFather)
BOT_TOKEN = "8622206938:AAH93p9tQW9evujjRxK0jDpTIy109kkh3zY"

# Инициализация
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())
router = Router()
dp.include_router(router)


# Определение состояний FSM
class LanguageState(StatesGroup):
    waiting_for_language = State()


# Тексты бота на двух языках
TEXTS = {
    "ru": {
        "welcome": (
            "👋 **Добро пожаловать в бот Центра развития молодежных инициатив!**\n\n"
            "Мы помогаем молодежи реализовывать идеи, развивать навыки и участвовать "
            "в важных социальных и волонтёрских проектах.\n\n"
            "Выберите интересующий вас раздел в меню ниже 👇"
        ),
        "btn_about": "ℹ️ О нас",
        "btn_directions": "🎯 Направления",
        "btn_projects": "🚀 Реализуемые проекты",
        "btn_contacts": "📞 Контакты",
        "btn_lang": "🌐 Тілді ауыстыру",
        "about": (
            "🏢 **О Центре развития молодежных инициатив**\n\n"
            "Наш Центр — это площадка для самореализации, поддержки и развития "
            "молодежных стартапов, волонтёрских движений и социальных инициатив.\n\n"
            "📌 **Наша миссия:** Создание условий для всестороннего развития молодежи, "
            "формирование гражданской активности и лидерских качеств."
        ),
        "directions": (
            "🎯 **Основные направления работы:**\n\n"
            "1. 🤝 **Волонтёрство и социальная работа** — поддержка добровольцев и экологических акций.\n"
            "2. 💡 **Молодежное предпринимательство** — помощь в запуске стартапов и бизнес-проектов.\n"
            "3. 🎓 **Образование и тренинги** — мастер-классы, языковые клубы, софт-скиллс.\n"
            "4. ⚖️ **Правовая и психологическая консультация** — бесплатная помощь молодежи."
        ),
        "projects": (
            "🚀 **Текущие и реализуемые проекты:**\n\n"
            "• **«Заң, Тәртіп, Болашақ»** — проект по правовой грамотности и формированию нулевой терпимости к правонарушениям.\n"
            "• **«Молодежный лидер»** — ежегодный конкурс лучших социальных инициатив.\n"
            "• **«Таза Қазақстан»** — экологические субботники и волонтерские десанты."
        ),
        "contacts": (
            "📞 **Контакты и социальные сети:**\n\n"
            "📍 **Адрес:** г. Тараз, ул. Желтоксан, 78\n"
            "📱 **Телефон:** +7 (700) 000-00-00\n"
            "📧 **E-mail:** info@crmi.kz\n"
            "🌐 **Instagram:** @crmi_official\n\n"
            "⏰ **Режим работы:** Пн-Пт с 09:00 до 18:00 (перерыв 13:00-14:30)"
        ),
        "choose_lang": "Пожалуйста, выберите язык / Тілді таңдаңыз:",
    },
    "kk": {
        "welcome": (
            "👋 **Жастар бастамаларын дамыту орталығының ботына кош келдіңіз!**\n\n"
            "Биз жастарға өз идеяларын жүзеге асыруға, дағдыларын дамытуға және "
            "маңызды әлеуметтік пен еріктілер жобаларына қатысуға көмектесеміз.\n\n"
            "Төмендегі мәзірден қажетті бөлімді таңдаңыз 👇"
        ),
        "btn_about": "ℹ️ Біз туралы",
        "btn_directions": "🎯 Бағыттар",
        "btn_projects": "🚀 Жүзеге асырылатын жобалар",
        "btn_contacts": "📞 Байланыстар",
        "btn_lang": "🌐 Сменить язык",
        "about": (
            "🏢 **Жастар бастамаларын дамыту орталығы туралы**\n\n"
            "Бұл орталық — жастардың өзін-өзі жүзеге асыруына, жастар стартаптарын, "
            "еріктілер қозғалысын және әлеуметтік бастамаларды қолдауға арналған алаң.\n\n"
            "📌 **Біздің миссиямыз:** Жастардың жан-жақты дамуына жағдай жасау, "
            "азаматтық белсенділік пен көшбасшылық қасиеттерді қалыптастыру."
        ),
        "directions": (
            "🎯 **Негізгі жұмыс бағыттары:**\n\n"
            "1. 🤝 **Еріктілік және әлеуметтік жұмыс** — волонтерлар мен экологиялық акцияларды қолдау.\n"
            "2. 💡 **Жас кәсіпкерлік** — стартаптар мен бизнес-жобаларды бастауға көмек.\n"
            "3. 🎓 **Білім беру және тренингтер** — шеберлік сыныптары, тілдік клубтар.\n"
            "4. ⚖️ **Құқықтық және психологилық кеңес** — жастарға тегін көмек көрсету."
        ),
        "projects": (
            "🚀 **Ағымдағы және жүзеге асырылатын жобалар:**\n\n"
            "• **«Заң, Тәртіп, Болашақ»** — құқықтық сауаттылықты арттыру және заңбұзушылыққа төзбеушілікті қалыптастыру жобасы.\n"
            "• **«Жас көшбасшы»** — үздік әлеуметтік бастамалардың жыл сайынғы конкурсы.\n"
            "• **«Таза Қазақстан»** — экологиялық сенбіліктер мен волонтерлік десанттар."
        ),
        "contacts": (
            "📞 **Байланыс ақпараты және әлеуметтік желілер:**\n\n"
            "📍 **Мекенжайы:** Тараз қ., Желтоқсан көш., 78\n"
            "📱 **Телефон:** +7 (700) 000-00-00\n"
            "📧 **E-mail:** info@crmi.kz\n"
            "🌐 **Instagram:** @crmi_official\n\n"
            "⏰ **Жұмыс уақыты:** Дүйсенбі-Жұма, 09:00 - 18:00 (үзіліс 13:00-14:30)"
        ),
        "choose_lang": "Тілді таңдаңыз / Пожалуйста, выберите язык:",
    },
}


# Клавиатура выбора языка (Inline)
def get_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🇷🇺 Русский", callback_data="set_lang_ru"
                ),
                InlineKeyboardButton(
                    text="🇰🇿 Қазақша", callback_data="set_lang_kk"
                ),
            ]
        ]
    )


# Главное меню (Reply Keyboard)
def get_main_menu(lang: str) -> ReplyKeyboardMarkup:
    t = TEXTS[lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=t["btn_about"]), KeyboardButton(text=t["btn_directions"])],
            [KeyboardButton(text=t["btn_projects"]), KeyboardButton(text=t["btn_contacts"])],
            [KeyboardButton(text=t["btn_lang"])],
        ],
        resize_keyboard=True,
    )


# Старт бота и выбор языка
@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.set_state(LanguageState.waiting_for_language)
    await message.answer(
        TEXTS["ru"]["choose_lang"],
        reply_markup=get_language_keyboard(),
    )


# Обработка выбора языка
@router.callback_query(F.data.startswith("set_lang_"))
async def process_language(callback_query, state: FSMContext):
    lang = callback_query.data.split("_")[2]
    await state.update_data(lang=lang)
    await state.set_state(None)

    await callback_query.message.delete()
    await callback_query.message.answer(
        TEXTS[lang]["welcome"],
        parse_mode="Markdown",
        reply_markup=get_main_menu(lang),
    )


# Смена языка через главную кнопку
@router.message(F.text.in_({"🌐 Тілді ауыстыру", "🌐 Сменить язык"}))
async def change_language(message: Message, state: FSMContext):
    await state.set_state(LanguageState.waiting_for_language)
    await message.answer(
        TEXTS["ru"]["choose_lang"],
        reply_markup=get_language_keyboard(),
    )


# Универсальный обработчик для текстовых кнопок
@router.message(F.text)
async def handle_menu(message: Message, state: FSMContext):
    user_data = await state.get_data()
    lang = user_data.get("lang", "ru")  # По умолчанию русский
    t = TEXTS[lang]

    if message.text == t["btn_about"]:
        await message.answer(t["about"], parse_mode="Markdown")
    elif message.text == t["btn_directions"]:
        await message.answer(t["directions"], parse_mode="Markdown")
    elif message.text == t["btn_projects"]:
        await message.answer(t["projects"], parse_mode="Markdown")
    elif message.text == t["btn_contacts"]:
        await message.answer(t["contacts"], parse_mode="Markdown")


async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
