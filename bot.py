"""
Lisn.dev Support Bot - Telegram bot for customer support.

Commands:
  /start - Welcome message and bot introduction
  /help - Show available commands and support info
  /contact - Contact support team
  /pricing - Show pricing information
  /docs - Link to documentation
"""

import os
import logging
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, CallbackQueryHandler

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_USER_ID = int(os.getenv("ADMIN_USER_ID", "5430618568"))

WELCOME_MESSAGE = """
👋 *Welcome to Lisn.dev Support!*

I'm here to help you with any questions about our voice and text AI analysis platform.

*What I can help you with:*
• 💰 Pricing and plans
• 📚 Documentation and guides
• 🔧 Technical support
• 💼 Enterprise inquiries

Use the commands below or just send me a message!
"""

HELP_MESSAGE = """
📋 *Available Commands:*

/start - Welcome message
/help - Show this help menu
/pricing - View pricing plans
/docs - Access documentation
/contact - Contact our team

💬 *Or just type your question* and our team will get back to you!
"""

PRICING_MESSAGE = """
💰 *Lisn.dev Pricing Plans*

*🆓 Free Plan - $0/month*
• $5 credit for verified users
• Basic analytics
• Email support
• API access

*⭐ Pro Plan - $20/month*
• 1,000 requests per month
• Advanced analytics
• Priority support
• Custom webhooks

*🏢 Enterprise - Custom*
• Unlimited requests
• Dedicated support
• SLA guarantee
• Custom integrations

👉 [View Full Pricing](https://lisn.dev/#pricing)
👉 [Go to App](https://app.lisn.dev/billing)
"""

DOCS_MESSAGE = """
📚 *Documentation & Resources*

• 🌐 [Website](https://lisn.dev)
• 📖 [API Documentation](https://docs.lisn.dev)
• 🚀 [Quick Start Guide](https://docs.lisn.dev/quickstart)
• 💻 [GitHub Examples](https://github.com/lisn-dev)

Need more help? Just send us a message!
"""

CONTACT_MESSAGE = """
📞 *Contact Us*

• 📧 Email: info@lisn.dev
• 💼 Enterprise: sales@lisn.dev
• 🌐 Website: https://lisn.dev

Or just type your question here and we'll respond as soon as possible!
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send welcome message when /start is issued."""
    keyboard = [
        [
            InlineKeyboardButton("💰 Pricing", callback_data="pricing"),
            InlineKeyboardButton("📚 Docs", callback_data="docs"),
        ],
        [
            InlineKeyboardButton("📞 Contact", callback_data="contact"),
            InlineKeyboardButton("🚀 Open App", url="https://app.lisn.dev"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        WELCOME_MESSAGE,
        parse_mode="Markdown",
        reply_markup=reply_markup
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send help message when /help is issued."""
    await update.message.reply_text(HELP_MESSAGE, parse_mode="Markdown")


async def pricing(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send pricing info when /pricing is issued."""
    keyboard = [
        [InlineKeyboardButton("🚀 Get Started", url="https://app.lisn.dev/billing")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(PRICING_MESSAGE, parse_mode="Markdown", reply_markup=reply_markup)


async def docs(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send docs links when /docs is issued."""
    await update.message.reply_text(DOCS_MESSAGE, parse_mode="Markdown")


async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send contact info when /contact is issued."""
    await update.message.reply_text(CONTACT_MESSAGE, parse_mode="Markdown")


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button callbacks."""
    query = update.callback_query
    await query.answer()
    
    if query.data == "pricing":
        keyboard = [[InlineKeyboardButton("🚀 Get Started", url="https://app.lisn.dev/billing")]]
        await query.message.reply_text(PRICING_MESSAGE, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == "docs":
        await query.message.reply_text(DOCS_MESSAGE, parse_mode="Markdown")
    elif query.data == "contact":
        await query.message.reply_text(CONTACT_MESSAGE, parse_mode="Markdown")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle incoming messages - forward to admin and provide auto-response."""
    user = update.effective_user
    message = update.message.text
    
    logger.info(f"Message from {user.username or user.id}: {message}")
    
    # Forward message to admin
    admin_notification = f"""
📩 *New Support Message*

*From:* {user.first_name} {user.last_name or ''}
*Username:* @{user.username or 'N/A'}
*User ID:* `{user.id}`

*Message:*
{message}
"""
    
    try:
        await context.bot.send_message(
            chat_id=ADMIN_USER_ID,
            text=admin_notification,
            parse_mode="Markdown"
        )
        logger.info(f"Message forwarded to admin {ADMIN_USER_ID}")
    except Exception as e:
        logger.error(f"Failed to forward message to admin: {e}")
    
    # Send confirmation to user
    response = f"""
✅ *Message Received!*

Thank you for reaching out. Our support team has been notified and will respond as soon as possible.

*Your message:*
_{message[:200]}{'...' if len(message) > 200 else ''}_

⏰ Typical response time: Within 24 hours

In the meantime, check out our [documentation](https://docs.lisn.dev) for quick answers!
"""
    
    await update.message.reply_text(response, parse_mode="Markdown")


def main() -> None:
    """Start the bot."""
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN not found in environment variables!")
        return
    
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("pricing", pricing))
    application.add_handler(CommandHandler("docs", docs))
    application.add_handler(CommandHandler("contact", contact))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Starting Lisn.dev Support Bot...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
