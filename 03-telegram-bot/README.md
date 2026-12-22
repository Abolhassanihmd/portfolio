# 🤖 Telegram Shop Bot

A complete e-commerce bot for Telegram: product catalog, per-user shopping cart, step-by-step order checkout, CSV order storage, and instant admin notifications. Built with python-telegram-bot v21 (async).

**🇮🇷 [نسخه فارسی](#فارسی---نسخه-ایرانی)**

## ✨ Features

- **Product catalog** — inline keyboard with prices formatted in Persian digits
- **Per-user shopping cart** — add products, view cart, total price calculation
- **Conversation-based checkout** — asks for name → phone with validation (python-telegram-bot `ConversationHandler`)
- **Order persistence** — every order saved to `orders.csv` (Excel-compatible, UTF-8 BOM for Persian)
- **Admin notifications** — instant Telegram message to the store owner on each new order
- **Secure config** — bot token stored in `.env` file, never hardcoded
- **Fully in Persian** — menus, buttons, and messages

## 🛠 Tech Stack

`Python 3.11` · `python-telegram-bot v21` (async) · `python-dotenv`

## 🚀 Setup

**1. Create a bot with [@BotFather](https://t.me/BotFather)** → `/newbot` → copy the token.

**2. Configure** — create a `.env` file next to the script:

```env
BOT_TOKEN=your_bot_token_here
ADMIN_CHAT_ID=your_numeric_telegram_id
```

> Get your numeric ID from [@userinfobot](https://t.me/userinfobot)

**3. Run:**

```bash
pip install -r requirements.txt
python telegram_bot.py
```

**4. Test:** open your bot in Telegram → `/start` → browse products → add to cart → checkout. Orders appear in `orders.csv` and the admin gets notified.

## 💡 Production Notes

For 24/7 hosting, deploy on a cheap VPS inside `tmux` or as a `systemd` service. The same codebase extends naturally to payment gateway integration, database storage, and admin panels.

## 📌 Notes

This is a demo/portfolio project with sample digital products. Product data lives in a simple dictionary for easy customization.

---

## فارسی — نسخه ایرانی

# 🤖 ربات فروشگاهی تلگرام

ربات کامل فروشگاهی برای تلگرام: کاتالوگ محصولات، سبد خرید اختصاصی هر کاربر، ثبت سفارش مرحله‌ای، ذخیره سفارش‌ها در CSV و اعلان لحظه‌ای به مدیر. ساخته‌شده با python-telegram-bot نسخه ۲۱ (async).

## ✨ امکانات

- **کاتالوگ محصولات** — دکمه‌های Inline با قیمت‌های نمایش داده شده به ارقام فارسی
- **سبد خرید اختصاصی هر کاربر** — افزودن محصول، مشاهده سبد، محاسبه مجموع
- **ثبت سفارش گفتگویی** — دریافت نام → شماره تماس با اعتبارسنجی (ConversationHandler)
- **ذخیره‌سازی سفارش‌ها** — هر سفارش در `orders.csv` (سازگار با اکسل، UTF-8 BOM برای فارسی)
- **اعلان به مدیر** — پیام فوری تلگرامی به صاحب فروشگاه با هر سفارش جدید
- **تنظیمات امن** — توکن ربات در فایل `.env` نگهداری می‌شود، هرگز در کد هاردکد نیست
- **کاملاً فارسی** — منوها، دکمه‌ها و پیام‌ها

## 🛠 تکنولوژی‌ها

`Python 3.11` · `python-telegram-bot v21` (async) · `python-dotenv`

## 🚀 راه‌اندازی

**۱. ساخت ربات با [@BotFather](https://t.me/BotFather)** → `/newbot` → توکن را کپی کنید.

**۲. تنظیمات** — کنار اسکریپت یک فایل `.env` بسازید:

```env
BOT_TOKEN=توکن_ربات_شما
ADMIN_CHAT_ID=آیدی_عددی_شما
```

> آیدی عددی خود را از [@userinfobot](https://t.me/userinfobot) بگیرید.

**۳. اجرا:**

```bash
pip install -r requirements.txt
python telegram_bot.py
```

**۴. تست:** ربات را در تلگرام باز کنید → `/start` → مرور محصولات → افزودن به سبد → ثبت سفارش. سفارش‌ها در `orders.csv` ذخیره می‌شوند و مدیر مطلع می‌شود.

## 💡 نکات نگه‌داری

برای اجرای ۲۴/۷، روی یک VPS ارزان داخل `tmux` یا به‌صورت سرویس `systemd` مستقر کنید. همین کد به‌صورت طبیعی به درگاه پرداخت، دیتابیس و پنل مدیریت قابل توسعه است.

## 📌 نکته

این پروژه یک نمونه‌کار نمایشی با محصولات دیجیتال نمونه است. اطلاعات محصولات در یک دیکشنری ساده نگهداری می‌شود که به‌راحتی قابل تغییر است.

