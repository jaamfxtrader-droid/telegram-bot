import os
import json
import logging
from typing import List
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ---------------------------
# CONFIG
# ---------------------------
TOKEN = os.environ.get("TG_TOKEN") or "8049301727:AAF6xdqfJlZ_Az578S8Vb3ekqnkkiIFr6KI"
ADMIN_ID = int(os.environ.get("ADMIN_ID") or "8394582610")
SUBS_FILE = "subscribers.json"

# ---------------------------
# Logging
# ---------------------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ---------------------------
# Subscriber helpers
# ---------------------------
def load_subscribers() -> List[int]:
    if not os.path.exists(SUBS_FILE):
        return []
    try:
        with open(SUBS_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []

def save_subscribers(subs: List[int]):
    with open(SUBS_FILE, "w") as f:
        json.dump(subs, f)

def add_subscriber(user_id: int):
    subs = load_subscribers()
    if user_id not in subs:
        subs.append(user_id)
        save_subscribers(subs)

# ---------------------------
# Start Menu
# ---------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    add_subscriber(user_id)

    keyboard = [
        [InlineKeyboardButton("💳 Payment Methods", callback_data="payment")],
        [InlineKeyboardButton("📚 Course Info", callback_data="course")],
        [InlineKeyboardButton("💼 Funded Packages", callback_data="funded")],
        [InlineKeyboardButton("⚙️ Account Management", callback_data="manage")],
        [InlineKeyboardButton("🤝 Referral", callback_data="referral")],
        [InlineKeyboardButton("⭐ VIP Signals", callback_data="vip")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.message:
        await update.message.reply_text(
            "👋 Assalamualaikum Gold Hunter!\n\n"
            "Welcome — aap subscribe ho gaye hain.\n\n"
            "Commands:\n"
            "/vip - VIP signals info\n"
            "/course - Course info\n"
            "/funded - Funded account packages\n"
            "/manage - Account management\n"
            "/referral - Exness referral\n"
            "/payment - Payment methods\n"
            "/broadcast <msg> (admin only)",
            reply_markup=reply_markup
        )
    elif update.callback_query:
        await update.callback_query.message.reply_text(
            "⬅️ Back to Main Menu",
            reply_markup=reply_markup
        )

# ---------------------------
# Updated Menu Handlers
# ---------------------------
async def vip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⬅️ Back to Main Menu", callback_data="main_menu")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "⭐ *VIP Premium Signals*\n\n"
        "🎯 High-probability Gold & FX signals 🚀\n"
        "• Private VIP Group Access\n"
        "• Weekly Live Market Review Sessions\n"
        "• Real-time Trade Entries & Analysis\n\n"
        "💰 *$100/month*  |  *$399 lifetime access*\n\n"
        "📩 Contact Admin to Join: @Xauforexadmin",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

async def course(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⬅️ Back to Main Menu", callback_data="main_menu")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "📘 *Trading Course — Next Batch Starts Soon!*\n\n"
        "🎓 What’s Included:\n"
        "• 8 Live Classes (with Recordings)\n"
        "• PDF Notes\n"
        "• Private Group Support\n\n"
        "🎟️ *Early Bird:* $180  *(Regular: $280)*\n\n"
        "📩 Reserve your spot: @Xauforexadmin",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

async def funded(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⬅️ Back to Main Menu", callback_data="main_menu")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "💼 *Funded Account Packages:*\n\n"
        "🎯 Choose from the following packages:\n"
        "• $50K Funded → *$200*\n"
        "• $100K Funded → *$300*\n"
        "• $200K Funded → *$400*\n\n"
        "✅ Challenge Passed Included\n"
        "📈 With risk management support\n\n"
        "📩 Contact Admin: @Xauforexadmin",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

async def manage(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⬅️ Back to Main Menu", callback_data="main_menu")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "⚙️ *Account Management:*\n\n"
        "We offer account management services:\n"
        "• Weekly profits (10% - 30%)\n"
        "• No upfront fees\n"
        "• Profit sharing 70/30\n"
        "• Safe & risk-managed trading\n\n"
        "📩 Contact: @Xauforexadmin",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

async def referral(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⬅️ Back to Main Menu", callback_data="main_menu")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🤝 *Referral Program:*\n\n"
        "Join Exness through our link:\n"
        "[Click here to register](https://www.exness.com/a/yourreferrallink)\n\n"
        "• Get special bonuses\n"
        "• Free signals for referrals\n"
        "• Lifetime support\n\n"
        "📩 Contact: @Xauforexadmin",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

async def payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⬅️ Back to Main Menu", callback_data="main_menu")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "💳 *Payment Methods:*\n\n"
        "• *USDT (TRC20):* `TUFjSNifAKryRJv83e4FiResWBHtLAy8VQ`\n"
        "• *BTC:* `1DVyMBFzEHasRDv1pNFNQtyokU2Sz5ir5x`\n"
        "• *Skrill:* `jaambinance87@gmail.com`\n\n"
        "📩 For confirmation: @Xauforexadmin",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )

# ---------------------------
# Button Handler
# ---------------------------
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "main_menu":
        await start(update, context)
    elif query.data == "payment":
        await payment(update, context)
    elif query.data == "course":
        await course(update, context)
    elif query.data == "funded":
        await funded(update, context)
    elif query.data == "manage":
        await manage(update, context)
    elif query.data == "referral":
        await referral(update, context)
    elif query.data == "vip":
        await vip(update, context)

# ---------------------------
# Admin Broadcast
# ---------------------------
async def broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id != ADMIN_ID:
        await update.message.reply_text("🚫 Sirf admin is command ko use kar sakta hai.")
        return

    if not context.args:
        await update.message.reply_text("⚠️ Usage: /broadcast <message>")
        return

    message = " ".join(context.args)
    subs = load_subscribers()

    count = 0
    for uid in subs:
        try:
            await context.bot.send_message(chat_id=uid, text=message)
            count += 1
        except Exception as e:
            logger.warning(f"Failed to send to {uid}: {e}")

        await update.message.reply_text(f"✅ Broadcast sent to {count} subscribers.")

# ---------------------------
# MAIN
# ---------------------------
def main():
    app = Application.builder().token(TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("vip", vip))
    app.add_handler(CommandHandler("course", course))
    app.add_handler(CommandHandler("funded", funded))
    app.add_handler(CommandHandler("manage", manage))
    app.add_handler(CommandHandler("referral", referral))
    app.add_handler(CommandHandler("payment", payment))
    app.add_handler(CommandHandler("broadcast", broadcast))

    # Buttons
    app.add_handler(CallbackQueryHandler(button_handler))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()

