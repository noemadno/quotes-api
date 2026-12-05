# 💬 Quotes API

یک API ساده برای دریافت نقل‌قول‌های الهام‌بخش از نویسندگان، شاعران و فیلسوفان مختلف که با استفاده از Python و Flask ساختم.

## ✨ امکانات

- 📚 دریافت تمام نقل‌قول‌ها
- 🔍 دریافت نقل‌قول بر اساس شناسه (ID)
- 🎲 دریافت یک نقل‌قول تصادفی
- 🏷️ دریافت فهرست دسته‌بندی‌ها
- 📦 ارائه اطلاعات در قالب JSON

## 🚀 اجرا

ابتدا مخزن را دریافت کنید:

```bash
git clone https://github.com/noemadno/quotes-api.git
```

وارد پوشه پروژه شوید:

```bash
cd quotes-api
```

ساخت محیط مجازی:

```bash
python -m venv .venv
```

فعال‌سازی محیط مجازی در ویندوز:

```bash
.venv\Scripts\activate
```

نصب Flask:

```bash
pip install Flask
```

اجرای پروژه:

```bash
flask --app quotes_api run
```

آدرس پیش‌فرض API:

```text
http://127.0.0.1:5000
```

## 🔗 مسیرهای API

| متد | مسیر | توضیحات |
|---|---|---|
| GET | `/api/quotes/` | دریافت تمام نقل‌قول‌ها |
| GET | `/api/quotes/1` | دریافت نقل‌قول با شناسه |
| GET | `/api/quotes/random` | دریافت نقل‌قول تصادفی |
| GET | `/api/quotes/categories` | دریافت دسته‌بندی‌ها |

## 🛠️ تکنولوژی‌ها

- 🐍 Python
- 🌶️ Flask
- 📄 JSON