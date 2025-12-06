
import logging
import os
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# ID менеджера для пересылки сообщений (получи через /getid)
MANAGER_USER_ID = 503323915  # TODO: Заменить на реальный ID менеджера
AGENCY_USERNAME = "@TheMissBlissAgency"  # Основной канал/юзернейм

async def start_client(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Стартовое меню для клиентов"""
    user = update.effective_user
    
    keyboard = [
        ["💬 Связаться с менеджером", "📅 Забронировать встречу"],
        ["💰 Услуги и цены", "👑 Наши модели"],
        ["📍 Контакты", "ℹ️ О нас"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    welcome = (
        f"👋 Здравствуйте, {user.first_name}!\n\n"
        "*Добро пожаловать в Miss Bliss Agency!*\n\n"
        "🏆 *Элитное сопровождение в Москве и Санкт-Петербурге*\n\n"
        "🔹 VIP-сопровождение на мероприятия\n"
        "🔹 Свидания и романтические встречи\n"
        "🔹 Деловые ужины и переговоры\n"
        "🔹 Путешествия и отдых\n\n"
        "Выберите интересующий вас раздел:"
    )
    
    await update.message.reply_text(welcome, reply_markup=reply_markup, parse_mode='Markdown')

async def contact_manager(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Связь с менеджером"""
    keyboard = [
        [InlineKeyboardButton("📱 Написать в Telegram", url=f"tg://user?id={MANAGER_USER_ID}")],
        [InlineKeyboardButton("🌐 Наш канал", url=f"https://t.me/{AGENCY_USERNAME[1:]}")],
        [InlineKeyboardButton("💻 Сайт агентства", url="https://missbliss.su")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "📞 *Связь с менеджером*\n\n"
        "Для консультации, бронирования или вопросов:\n\n"
        "• *Менеджер:* @JoyProvider\n"
        "• *Работаем:* 24/7\n"
        "• *Ответ в течение:* 15 минут\n\n"
        "Вы также можете написать нам на сайт:",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def book_meeting(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Бронирование встречи"""
    await update.message.reply_text(
        "📅 *Забронировать встречу*\n\n"
        "Для бронирования встречи с нашей моделью:\n\n"
        "1. Посмотрите анкеты в разделе '👑 Наши модели'\n"
        "2. Свяжитесь с менеджером через раздел '💬 Связаться'\n"
        "3. Укажите предпочтительную дату, время и пожелания\n"
        "4. Менеджер подберет подходящую модель и согласует детали\n\n"
        "Мы гарантируем полную конфиденциальность и профессиональный подход.",
        parse_mode='Markdown'
    )

async def show_prices(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Услуги и цены"""
    prices = (
        "💰 *Услуги и цены*\n\n"
        "Стоимость зависит от:\n"
        "• Продолжительности встречи (от 2 часов)\n"
        "• Типа мероприятия\n"
        "• Выбранной модели (Standard/Premium/VIP)\n\n"
        "*Примерные расценки:*\n"
        "• 2 часа: от 30.000 ₽\n"
        "• 4 часа: от 50.000 ₽\n"
        "• Вечер (6+ часов): от 80.000 ₽\n"
        "• Сутки: от 150.000 ₽\n\n"
        "💎 *VIP-модели:* +50% к стоимости\n\n"
        "Для точного расчета свяжитесь с менеджером."
    )
    
    keyboard = [[InlineKeyboardButton("💬 Уточнить у менеджера", callback_data="ask_manager")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(prices, reply_markup=reply_markup, parse_mode='Markdown')

async def show_models(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Наши модели"""
    await update.message.reply_text(
        "👑 *Наши модели*\n\n"
        "В нашем агентстве работают профессиональные модели:\n\n"
        "• *Славянская внешность* (блондинки, брюнетки, шатенки)\n"
        "• *Азиатская внешность*\n"
        "• *Латиноамериканская внешность*\n\n"
        "Все модели:\n"
        "✅ Имеют модельную внешность\n"
        "✅ Образование и интеллигентность\n"
        "✅ Владение иностранными языками\n"
        "✅ Опыт сопровождения на мероприятиях\n\n"
        "Для знакомства с моделями и просмотра анкет обратитесь к менеджеру.",
        parse_mode='Markdown'
    )

async def show_contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Контакты агентства"""
    contacts = (
        "📍 *Контакты агентства*\n\n"
        "🏢 *Miss Bliss Agency*\n\n"
        "✉️ *Telegram:* @TheMissBlissAgency\n"
        "👤 *Менеджер:* @JoyProvider\n"
        "🌐 *Сайт:* https://missbliss.su\n\n"
        "📍 *Города:*\n"
        "• Москва\n"
        "• Санкт-Петербург\n\n"
        "⏰ *Режим работы:* 24/7\n"
        "🚗 *Трансфер:* предоставляется\n"
        "🏨 *Отели:* партнерские скидки"
    )
    
    keyboard = [
        [InlineKeyboardButton("💬 Написать менеджеру", url=f"tg://user?id={MANAGER_USER_ID}")],
        [InlineKeyboardButton("🌐 Перейти на сайт", url="https://missbliss.su")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(contacts, reply_markup=reply_markup, parse_mode='Markdown')

async def show_about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Об агентстве"""
    about = (
        "ℹ️ *О Miss Bliss Agency*\n\n"
        "Мы — элитное эскорт-агентство с безупречной репутацией.\n\n"
        "*Наша миссия:*\n"
        "Предоставлять клиентам элитное сопровождение высшего класса.\n\n"
        "*Наши преимущества:*\n"
        "• Профессиональный отбор моделей\n"
        "• Полная конфиденциальность\n"
        "• Индивидуальный подход\n"
        "• Работаем с 2003 года\n"
        "• Только проверенные клиенты\n\n"
        "*Гарантируем:*\n"
        "✅ Пунктуальность и надежность\n"
        "✅ Дискретность\n"
        "✅ Высокий уровень сервиса\n"
        "✅ Безопасность\n\n"
        "Доверьтесь профессионалам!"
    )
    
    await update.message.reply_text(about, parse_mode='Markdown')

async def forward_to_manager(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Пересылает сообщение клиента менеджеру"""
    user = update.effective_user
    message_text = update.message.text
    
    # Формируем сообщение для менеджера
    manager_message = (
        f"📩 *Новое сообщение от клиента*\n\n"
        f"👤 *Клиент:* {user.full_name}\n"
        f"🆔 *ID:* {user.id}\n"
        f"📝 *Сообщение:*\n{message_text}"
    )
    
    try:
        # Отправляем менеджеру
        await context.bot.send_message(
            chat_id=MANAGER_USER_ID,
            text=manager_message,
            parse_mode='Markdown'
        )
        
        # Подтверждаем клиенту
        await update.message.reply_text(
            "✅ Ваше сообщение отправлено менеджеру!\n"
            "Он свяжется с вами в ближайшее время.",
            reply_markup=ReplyKeyboardMarkup([["💬 Связаться с менеджером"]], resize_keyboard=True)
        )
        
    except Exception as e:
        logger.error(f"Ошибка пересылки сообщения: {e}")
        await update.message.reply_text(
            "❌ Не удалось отправить сообщение.\n"
            "Попробуйте связаться напрямую: @JoyProvider"
        )

async def handle_menu_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка кнопок меню"""
    user_text = update.message.text
    
    if user_text == "💬 Связаться с менеджером":
        await contact_manager(update, context)
    elif user_text == "📅 Забронировать встречу":
        await book_meeting(update, context)
    elif user_text == "💰 Услуги и цены":
        await show_prices(update, context)
    elif user_text == "👑 Наши модели":
        await show_models(update, context)
    elif user_text == "📍 Контакты":
        await show_contacts(update, context)
    elif user_text == "ℹ️ О нас":
        await show_about(update, context)
    else:
        # Если это не команда меню, пересылаем менеджеру
        await forward_to_manager(update, context)

def main():
    # Токен для клиентского бота (НОВЫЙ токен!)
    CLIENT_BOT_TOKEN = os.environ.get('CLIENT_BOT_TOKEN')
    if not CLIENT_BOT_TOKEN:
        logger.error("ОШИБКА: Переменная CLIENT_BOT_TOKEN не задана.")
        return
    
    application = Application.builder().token(CLIENT_BOT_TOKEN).build()
    
    # Регистрация обработчиков
    application.add_handler(CommandHandler("start", start_client))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu_buttons))
    
    # Настройка вебхука для Render
    RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')
    if RENDER_EXTERNAL_HOSTNAME:
        PORT = int(os.environ.get('PORT', 10000))
        WEBHOOK_URL = f"https://{RENDER_EXTERNAL_HOSTNAME}/"
        application.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=CLIENT_BOT_TOKEN,
            webhook_url=WEBHOOK_URL + CLIENT_BOT_TOKEN,
        )
        logger.info(f"Клиентский бот запущен в режиме Webhook")
    else:
        logger.info("Запуск клиентского бота в режиме polling...")
        application.run_polling()

if __name__ == '__main__':
    main()