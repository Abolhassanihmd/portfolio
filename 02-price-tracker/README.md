# 📊 Product Price Tracker — Web Scraper

A Python automation script that monitors product prices on e-commerce websites, stores price history in CSV (Excel-compatible), and reports price changes between runs.

**🇮🇷 [نسخه فارسی](#فارسی---نسخه-ایرانی)**

## ✨ Features

- **Configurable targets** — track any product by URL + CSS selector
- **Persian digits support** — parses ۲۴۵,۰۰۰ style numbers (Farsi/Arabic → Latin)
- **Price history in CSV** — opens directly in Excel with proper UTF-8 BOM encoding for Persian text
- **Change detection** — reports increase 🔺 / decrease 🔻 / no change ⏸ between runs
- **Robust error handling** — never crashes on dead links, timeouts, or missing selectors
- **Real-world tested** — running against [Taaghche.com](https://taaghche.com) (Iranian book store)

## 🛠 Tech Stack

`Python 3.11` · `requests` · `BeautifulSoup4`

## 🚀 Setup & Run

```bash
pip install -r requirements.txt
python price_tracker.py
```

Configure products in the `PRODUCTS` list — each entry needs a name, URL, and CSS selector for the price element (find it via browser Inspect).

## 💡 Real-World Use Cases

- Price monitoring for online sellers (competitor tracking)
- E-commerce price drop alerts (can be extended with a Telegram bot notification)
- Data collection pipelines for market research

## 📌 Notes

This is a demo/portfolio project built as a showcase. The same architecture works for any website — change the URL and selector, and you have a new scraper in minutes.

---

## فارسی — نسخه ایرانی

# 📊 ردیاب قیمت محصول — خزنده وب

اسکریپت اتوماسیون پایتون برای پایش قیمت محصولات در سایت‌های فروشگاهی، ذخیره سابقه قیمت در فایل CSV (سازگار با اکسل) و گزارش تغییرات قیمت بین اجراها.

## ✨ امکانات

- **تنظیم‌پذیر برای هر سایتی** — کافیست URL و سلکتور CSS قیمت را بدهید
- **پشتیبانی از ارقام فارسی** — اعداد مثل ۲۴۵,۰۰۰ را می‌فهمد (تبدیل فارسی/عربی به لاتین)
- **سابقه قیمت در CSV** — مستقیم در اکسل باز می‌شود با انکودینگ UTF-8 BOM برای نمایش صحیح فارسی
- **تشخیص تغییر** — افزایش 🔺 / کاهش 🔻 / بدون تغییر ⏸ بین اجراها گزارش می‌شود
- **مدیریت خطای کامل** — با لینک خراب، تایم‌اوت یا سلکتور ناموجود هرگز کرش نمی‌کند
- **تست‌شده در دنیای واقعی** — روی سایت طاقچه (فروشگاه کتاب) اجرا شده

## 🛠 تکنولوژی‌ها

`Python 3.11` · `requests` · `BeautifulSoup4`

## 🚀 راه‌اندازی

```bash
pip install -r requirements.txt
python price_tracker.py
```

محصولات را در لیست `PRODUCTS` تنظیم کنید — هر مورد شامل نام، URL و سلکتور CSS المان قیمت (با Inspect مرورگر پیدا می‌شود).

## 💡 کاربردهای واقعی

- رصد قیمت رقبا برای فروشندگان آنلاین
- اطلاع‌رسانی افت قیمت فروشگاه‌ها (قابل اتصال به ربات تلگرام)
- جمع‌آوری داده برای تحقیقات بازار

## 📌 نکته

این پروژه یک نمونه‌کار نمایشی است. همین معماری برای هر سایتی کار می‌کند — URL و سلکتور را عوض کنید و در چند دقیقه یک خزنده جدید دارید.

