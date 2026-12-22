# ============================================================
# ردیاب قیمت محصول (Price Tracker)
# ============================================================
# این اسکریپت قیمت محصولات را از سایت‌های مختلف می‌خواند،
# در فایل Excel ذخیره می‌کند و اگر قیمت نسبت به دفعه قبل
# کاهش یافته باشد، هشدار می‌دهد.
#
# اجرا:  python price_tracker.py
# ============================================================

import csv
import os
import sys
from datetime import datetime

import requests
from bs4 import BeautifulSoup

# جلوگیری از خطای انکودینگ ایموجی‌ها در کنسول ویندوز
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ---------- تنظیمات ----------
# مسیر پوشه‌ای که اسکریپت در آن قرار دارد (برای ذخیره فایل کنار اسکریپت)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# برای هر محصول: نام، آدرس صفحه و سلکتور CSS قیمت
# سلکتور قیمت را با راست‌کلیک روی قیمت در مرورگر → Inspect پیدا کنید
PRODUCTS = [
    {
        "name": "کتاب پروتکل‌ها (طاقچه)",
        "url": "https://taaghche.com/book/347356",
        "price_selector": "p[class*='bookBuyButtons_price__']",
    },
    {
        "name": "کتاب گرگ در لباس میش (طاقچه)",
        "url": "https://taaghche.com/book/348814",
        "price_selector": "p[class*='bookBuyButtons_price__']",
    },
]

# فایل سابقه قیمت‌ها (همیشه کنار خود اسکریپت ذخیره می‌شود)
HISTORY_FILE = os.path.join(SCRIPT_DIR, "price_history.csv")
TIMEOUT = 15                          # حداکثر زمان انتظار برای پاسخ سرور
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}


def fetch_price(url: str, selector: str):
    """صفحه محصول را می‌گیرد و قیمت آن را برمی‌گرداند."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()
        response.encoding = "utf-8"  # جلوگیری از خرابی کاراکترهای خاص مثل £
    except requests.RequestException as exc:
        return None, f"خطا در دریافت صفحه: {exc}"

    soup = BeautifulSoup(response.text, "html.parser")

    element = soup.select_one(selector)
    if element is None:
        return None, "سلکتور قیمت پیدا نشد"

    # استخراج فقط اعداد و ممیز از متن قیمت (حذف «قیمت:»، «تومان» و جداکننده هزارگان فارسی)
    price_text = element.get_text(strip=True)
    # تبدیل ارقام فارسی و عربی به لاتین
    fa_digits = "۰۱۲۳۴۵۶۷۸۹"
    ar_digits = "٠١٢٣٤٥٦٧٨٩"
    for i, d in enumerate(fa_digits):
        price_text = price_text.replace(d, str(i))
    for i, d in enumerate(ar_digits):
        price_text = price_text.replace(d, str(i))
    # حذف جداکننده هزارگان و نگه‌داشتن فقط اعداد
    cleaned = "".join(ch for ch in price_text if ch.isdigit() or ch == ".")
    try:
        return float(cleaned), price_text
    except ValueError:
        return None, f"قیمت قابل خواندن نیست: {price_text}"


def load_history() -> dict:
    """سابقه آخرین قیمت‌ها را از فایل CSV می‌خواند."""
    history = {}
    if not os.path.exists(HISTORY_FILE):
        return history
    # utf-8-sig: با BOM ذخیره شده تا اکسل فارسی را درست نشان دهد
    with open(HISTORY_FILE, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            history[row["name"]] = float(row["price"])
    return history


def save_history(results: list):
    """نتایج جدید را به فایل سابقه اضافه می‌کند."""
    exists = os.path.exists(HISTORY_FILE)
    with open(HISTORY_FILE, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["timestamp", "name", "price", "raw_price", "status"])
        for r in results:
            writer.writerow(
                [r["timestamp"], r["name"], r["price"], r["raw_price"], r["status"]]
            )


def main():
    print("=" * 60)
    print("📊 ردیاب قیمت — اجرا در", datetime.now().strftime("%Y-%m-%d %H:%M"))
    print("=" * 60)

    old_prices = load_history()
    results = []

    for product in PRODUCTS:
        name = product["name"]
        price, raw_price = fetch_price(product["url"], product["price_selector"])

        if price is None:
            print(f"❌ {name}: خطا — {raw_price}")
            continue

        old = old_prices.get(name)
        if old is None:
            status = "اولین ثبت"
        elif price < old:
            status = f"🔻 کاهش قیمت (قبلاً: {old})"
        elif price > old:
            status = f"🔺 افزایش قیمت (قبلاً: {old})"
        else:
            status = "⏸ بدون تغییر"

        print(f"💰 {name}: {raw_price} → {status}")
        results.append(
            {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "name": name,
                "price": price,
                "raw_price": raw_price,
                "status": status,
            }
        )

    if results:
        save_history(results)
        print(f"\n✅ {len(results)} محصول در فایل {HISTORY_FILE} ذخیره شد.")
    else:
        print("\n⚠️ هیچ محصولی با موفقیت بررسی نشد.")


if __name__ == "__main__":
    main()
