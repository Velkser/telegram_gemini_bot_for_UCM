import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv
import google.generativeai as genai

# Načítame premenné prostredia
load_dotenv()

# Získame tokeny
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# Nakonfigurujeme Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Systémový prompt pre model
SYSTEM_PROMPT = """Si užitočný a priateľský asistent v Telegram bote. 
Tvojou úlohou je poskytovať stručné, zrozumiteľné a užitočné odpovede na otázky používateľov.
Odpovedaj stručne, ale informatívne. Buď zdvorilý a priateľský.
Ak nepoznáš presnú odpoveď, poctivo to priznaj."""

# Inicializujeme model Gemini 2.0 Flash
model = genai.GenerativeModel(
    model_name='gemini-2.0-flash-exp',
    system_instruction=SYSTEM_PROMPT
)

# Slovník pre uloženie chat relácií každého používateľa
user_chats = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Príkaz /start - úvodná správa"""
    welcome_message = (
        "👋 Ahoj! Som inteligentný Telegram bot s AI technológiou.\n\n"
        "🤖 Používam Gemini 2.0 Flash na generovanie odpovedí\n"
        "💭 Pamätám si posledných 5 otázok a odpovedí z nášho rozhovoru\n"
        "💬 Jednoducho mi napíš akúkoľvek otázku a pokúsim sa ti pomôcť!\n\n"
        "📋 Použite /help pre ďalšie informácie a kontakt"
    )
    await update.message.reply_text(welcome_message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Príkaz /help - nápoveda a kontakt"""
    help_message = (
        "ℹ️ **Ako funguje tento bot?**\n\n"
        "🤖 Používam Gemini 2.0 Flash AI model\n"
        "💾 Pamätám si posledných 5 správ z našej konverzácie\n"
        "⚡ Odpovede generujem v reálnom čase\n\n"
        "📧 **Kontakt**\n"
        "Máš otázky alebo návrhy?\n"
        "Napíš mi na: vielkin1@ucm.sk\n\n"
        "Budem rád za tvoje správy!"
    )
    await update.message.reply_text(help_message, parse_mode='Markdown')


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Spracovanie všetkých ostatných správ pomocou Gemini"""
    user_id = update.effective_user.id
    user_message = update.message.text
    
    # Inicializujeme chat reláciu používateľa, ak neexistuje
    if user_id not in user_chats:
        user_chats[user_id] = {
            'chat': model.start_chat(history=[]),
            'message_count': 0
        }
    
    user_session = user_chats[user_id]
    
    try:
        # Odošleme dočasnú správu
        status_message = await update.message.reply_text("🤔 Premýšľam...")
        
        # Odošleme správu do chatu a získame odpoveď
        response = user_session['chat'].send_message(user_message)
        answer = response.text.strip()
        
        # Zvýšime počítadlo správ
        user_session['message_count'] += 1
        
        # Ak história presiahla 5 párov (10 správ), skrátime ju
        if user_session['message_count'] > 5:
            # Získame aktuálnu históriu
            history = user_session['chat'].history
            
            # Ponecháme iba posledných 10 správ (5 párov)
            if len(history) > 10:
                new_history = history[-10:]
                # Vytvoríme novú reláciu so skrátenou históriou
                user_session['chat'] = model.start_chat(history=new_history)
                user_session['message_count'] = 5
        
        # Aktualizujeme správu s odpoveďou
        await status_message.edit_text(answer)
        
    except Exception as e:
        print(f"Chyba pri spracovaní správy: {e}")
        await update.message.reply_text("Prepáč, nastala chyba pri zpracovaní tvojej správy.")

def main():
    """Spustenie bota"""
    # Kontrolujeme prítomnosť tokenov
    if not TOKEN:
        print("❌ Chyba: TELEGRAM_BOT_TOKEN nebol nájdený v .env súbore!")
        return
    
    if not GEMINI_API_KEY or GEMINI_API_KEY == 'your_gemini_api_key_here':
        print("❌ Chyba: GEMINI_API_KEY nie je nakonfigurovaný v .env súbore!")
        print("Získajte API kľúč tu: https://aistudio.google.com/app/apikey")
        return
    
    # Vytvoríme aplikáciu
    application = Application.builder().token(TOKEN).build()
    
    # Registrujeme obsluhu príkazov
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    
    # Obsluha pre všetky textové správy
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Spustíme bota
    print("🤖 Bot je spustený a pripravený na prácu!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
