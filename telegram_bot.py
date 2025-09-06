#!/usr/bin/env python3
"""
Simple version of the Novita Credit Bot for testing
"""

import asyncio
import logging
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from novita_api import get_credit_balance
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_USER_IDS, TELEGRAM_GROUP_IDS, CHECK_INTERVAL

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def is_allowed_chat(chat_id: int) -> bool:
    """Check if the chat is allowed (private user or specified group)"""
    # Allow private chats for specified users
    if chat_id in TELEGRAM_USER_IDS:
        return True
    # Allow specified groups
    if chat_id in TELEGRAM_GROUP_IDS:
        return True
    return False

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    chat_type = update.effective_chat.type
    logger.info(f"Start command received from user {user_id} in chat {chat_id} ({chat_type})")
    
    # Check if this chat is allowed
    if not is_allowed_chat(chat_id):
        logger.info(f"Chat {chat_id} not allowed, ignoring command")
        return
    
    await update.message.reply_text("✅ دستور /start دریافت شد!")
    
    welcome_message = """
🤖 خوش آمدید به ربات Novita Credit Checker!

این ربات روزی یک بار موجودی حساب Novita شما را بررسی می‌کند.

دستورات موجود:
/credit - دریافت موجودی فعلی
/help - راهنما
    """
    await update.message.reply_text(welcome_message)

async def credit_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /credit command"""
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    chat_type = update.effective_chat.type
    logger.info(f"Credit command received from user {user_id} in chat {chat_id} ({chat_type})")
    
    # Check if this chat is allowed
    if not is_allowed_chat(chat_id):
        logger.info(f"Chat {chat_id} not allowed, ignoring command")
        return
    
    await update.message.reply_text("✅ دستور /credit دریافت شد! در حال پردازش...")
    await update.message.reply_text("🔄 در حال دریافت موجودی حساب...")
    
    try:
        # Get credit balance
        credit_balance = get_credit_balance()
        
        if credit_balance is not None:
            # Convert credits to dollars (divide by 10000)
            dollar_amount = credit_balance / 10000
            message = f"""
💰 موجودی حساب Novita شما:

💳 موجودی: {dollar_amount:.2f} دلار
⏰ زمان بررسی: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """
        else:
            message = "❌ خطا در دریافت موجودی حساب. لطفاً دوباره تلاش کنید."
            
        await update.message.reply_text(message)
        
    except Exception as e:
        logger.error(f"Error in credit command: {e}")
        await update.message.reply_text("❌ خطا در دریافت موجودی حساب. لطفاً دوباره تلاش کنید.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    chat_type = update.effective_chat.type
    logger.info(f"Help command received from user {user_id} in chat {chat_id} ({chat_type})")
    
    # Check if this chat is allowed
    if not is_allowed_chat(chat_id):
        logger.info(f"Chat {chat_id} not allowed, ignoring command")
        return
    
    await update.message.reply_text("✅ دستور /help دریافت شد!")
    
    help_message = """
📖 راهنمای ربات Novita Credit Checker:

🔹 این ربات به صورت خودکار روزی یک بار موجودی حساب شما را بررسی می‌کند
🔹 در صورت تغییر موجودی، پیام اطلاع‌رسانی ارسال می‌شود

دستورات:
/start - شروع کار با ربات
/credit - دریافت موجودی فعلی
/help - نمایش این راهنما
    """
    await update.message.reply_text(help_message)

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    logger.error(f"Exception while handling an update: {context.error}")

def main():
    """Main function"""
    logger.info("Starting Simple Novita Credit Bot...")
    logger.info(f"Allowed users: {TELEGRAM_USER_IDS}")
    logger.info(f"Allowed groups: {TELEGRAM_GROUP_IDS}")
    
    # Create application
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("credit", credit_command))
    application.add_handler(CommandHandler("help", help_command))
    
    # Add error handler
    application.add_error_handler(error_handler)
    
    # Start the bot
    logger.info("Bot is starting...")
    application.run_polling(drop_pending_updates=True)
    
    logger.info("Bot stopped.")

if __name__ == "__main__":
    main() 