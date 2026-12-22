# ============================================================
# 🤖 ربات فروشگاهی تلگرام — نمونه‌کار شماره ۳
# ============================================================
# ربات فروش محصولات دیجیتال با سبد خرید، ثبت سفارش و
# ارسال سفارش‌ها به مدیر
#
# پیش‌نیاز: یک توکن ربات از @BotFather + کتابخانه python-telegram-bot
# اجرا:     python telegram_bot.py
# ============================================================

import csv
import os
import sys
from datetime import datetime

from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, Update
from telegram.ext import (
    Application, CallbackQueryHandler, CommandHandler, ConversationHandler,
    ContextTypes, MessageHandler, filters,
)

# خواندن توکن از فایل تنظیمات
load_dotenv("env_telegram.env")
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID", "")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ORDERS_FILE = os.path.join(SCRIPT_DIR, "orders.csv")

if not TOKEN:
    print("❌ توکن ربات پیدا نشد! فایل .env را با محتوای زیر بسازید:")
    print("   BOT_TOKEN=توکن_دریافتی_از_BotFather")
    sys.exit(1)

# ---------- اطلاعات محصولات فروشگاه ----------
PRODUCTS = {
    "1": {"name": "🎨 پک کامل قالب فروشگاهی", "price": 249_000},
    "2": {"name": "⚡ افزونه بهینه‌سازی سرعت", "price": 199_000},
    "3": {"name": "📊 داشبورد گزارش‌گیری فروش", "price": 320_000},
}

# مراحل گفتگوی ثبت سفارش
ASK_NAME, ASK_PHONE = range(2)

to_fa = lambda n: f"{n:,}".replace(",", "٬")  # جداکننده هزارگان فارسی


def get_cart(context: ContextTypes.DEFAULT_TYPE) -> dict:
    """سبد خرید کاربر را از حافظه‌ی این جلسه می‌خواند."""
    return context.user_data.setdefault("cart", {})


# ---------- دستور شروع ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = ReplyKeyboardMarkup(
        [["🛍 محصولات", "🛒 سبد خرید"], ["📞 پشتیبانی"]],
        resize_keyboard=True,
    )
    text = (
        "سلام و خوش آمدید به فروشگاه دیجیتال رایکا 👋\n\n"
        "اینجا می‌توانید محصولات حرفه‌ای دیجیتال را با تحویل آنی "
        "و پشتیبانی واقعی خریداری کنید.\n\n"
        "از منوی پایین انتخاب کنید 👇"
    )
    await update.message.reply_text(text, reply_markup=keyboard)


# ---------- منوها ----------
async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """پاسخ به دکمه‌های منوی اصلی."""
    choice = update.message.text

    if choice == "🛍 محصولات":
        buttons = [
            [InlineKeyboardButton(f"{p['name']} — {to_fa(p['price'])} تومان", callback_data=f"product:{pid}")]
            for pid, p in PRODUCTS.items()
        ]
        await update.message.reply_text(
            "لیست محصولات 👇 (روی محصول بزنید تا جزئیات را ببینید)",
            reply_markup=InlineKeyboardMarkup(buttons),
        )

    elif choice == "🛒 سبد خرید":
        await show_cart(update, context)

    elif choice == "📞 پشتیبانی":
        await update.message.reply_text(
            "برای پشتیبانی با ما در ارتباط باشید:\n"
            "📧 ایمیل: support@example.com\n"
            "🕐 پاسخگویی: هر روز ۹ صبح تا ۹ شب"
        )


async def show_cart(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cart = get_cart(context)
    if not cart:
        await update.effective_message.reply_text("🛒 سبد خرید شما خالی است.")
        return

    lines, total = [], 0
    for pid, qty in cart.items():
        p = PRODUCTS[pid]
        total += p["price"] * qty
        lines.append(f"• {p['name']} × {qty} — {to_fa(p['price'] * qty)} تومان")

    text = "🛒 سبد خرید شما:\n\n" + "\n".join(lines) + f"\n\n💰 مجموع: {to_fa(total)} تومان"
    await update.effective_message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("✅ ثبت سفارش", callback_data="checkout")]]
        ),
    )


# ---------- کلیک روی محصولات ----------
async def product_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    pid = query.data.split(":")[1]
    p = PRODUCTS[pid]
    cart = get_cart(context)
    cart[pid] = cart.get(pid, 0) + 1

    await query.edit_message_text(
        f"{p['name']}\n\n"
        f"💰 قیمت: {to_fa(p['price'])} تومان\n"
        f"✅ به‌روزرسانی مادام‌العمر\n"
        f"🚀 تحویل آنی پس از پرداخت\n\n"
        f"➕ یک عدد به سبد خرید اضافه شد! (مجموع: {cart[pid]} عدد)\n\n"
        "برای دیدن سبد، دکمه 🛒 سبد خرید را بزنید."
    )


# ---------- شروع ثبت سفارش ----------
async def checkout_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text("📝 لطفاً نام و نام خانوادگی خود را ارسال کنید:")
    return ASK_NAME


async def ask_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["order_name"] = update.message.text
    await update.message.reply_text("📱 لطفاً شماره تماس خود را ارسال کنید:")
    return ASK_PHONE


async def ask_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    phone = update.message.text.strip()
    # اعتبارسنجی: فقط رقم و حداقل ۱۰ کاراکتر
    if not (phone.isdigit() and len(phone) >= 10):
        await update.message.reply_text("❌ شماره تماس معتبر نیست. لطفاً فقط رقم بنویسید (مثلاً ۰۹۱۲...):")
        return ASK_PHONE

    cart = get_cart(context)
    total = sum(PRODUCTS[pid]["price"] * qty for pid, qty in cart.items())
    name = context.user_data["order_name"]
    products_text = " | ".join(
        PRODUCTS[pid]["name"] + "×" + str(qty) for pid, qty in cart.items()
    )

    # ذخیره سفارش در فایل CSV
    exists = os.path.exists(ORDERS_FILE)
    with open(ORDERS_FILE, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["datetime", "customer_name", "phone", "products", "total"])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            name, phone, products_text, total,
        ])

    # اطلاع‌رسانی سفارش به مدیر
    order_text = (
        "🧾 سفارش جدید!\n\n"
        f"👤 {name}\n📞 {phone}\n"
        f"🛒 {products_text}\n"
        f"💰 مجموع: {to_fa(total)} تومان"
    )
    if ADMIN_CHAT_ID:
        try:
            await context.bot.send_message(chat_id=ADMIN_CHAT_ID, text=order_text)
        except Exception:
            pass  # اگر آیدی مدیر تنظیم نشده باشد، خطا نگیر

    context.user_data["cart"] = {}  # خالی کردن سبد
    await update.message.reply_text(
        f"✅ سفارش شما ثبت شد {name} عزیز!\n\n"
        "همکاران ما برای تکمیل خرید و پرداخت با شما تماس می‌گیرند.\n"
        "🛍 برای خرید جدید، دکمه 🛍 محصولات را بزنید."
    )
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ ثبت سفارش لغو شد.")
    return ConversationHandler.END


# ---------- راه‌اندازی ربات ----------
def main():
    app = Application.builder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(checkout_start, pattern="^checkout$")],
        states={
            ASK_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, ask_name)],
            ASK_PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, ask_phone)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(conv_handler)
    app.add_handler(CallbackQueryHandler(product_detail, pattern="^product:"))
    app.add_handler(MessageHandler(filters.TEXT, menu))

    print("🤖 ربات در حال اجراست... (Ctrl+C برای توقف)")
    app.run_polling()


if __name__ == "__main__":
    main()
