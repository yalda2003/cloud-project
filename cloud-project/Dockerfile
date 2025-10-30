# استفاده از تصویر رسمی پایتون
FROM python:3.11-slim

# تعیین پوشه کاری داخل کانتینر
WORKDIR /app

# کپی کردن فایل‌های پروژه
COPY . /app

# نصب وابستگی‌ها
RUN pip install --no-cache-dir -r requirements.txt

# باز کردن پورت
EXPOSE 8000

# دستور اجرا
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
