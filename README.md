# پروژه سوپرمارکت آنلاین

## معرفی پروژه
این پروژه یک سوپرمارکت آنلاین است که با استفاده از Django و Django Rest Framework توسعه یافته است.  
هدف پروژه ارائه API کامل برای مدیریت کاربران، محصولات، سفارشات و سایر بخش‌های مرتبط است.

## ساختار پروژه
پروژه شامل 3 اپلیکیشن اصلی است: 
- **accounts**: مدیریت ثبت‌نام، ورود، احراز هویت و پروفایل کاربران  
- **products**: مدیریت محصولات، برندها، ویژگی‌ها و گروه‌بندی کالاها  
- **orders**: مدیریت سفارش‌ها، وضعیت سفارش، نوع پرداخت و سبد خرید  

## تکنولوژی‌ها و ابزارها
- Python 3.9+  
- Django 5.2.4  
- Django Rest Framework 3.16  
- MySQL با mysqlclient و mysql-connector-python  
- Pillow برای مدیریت تصاویر  
- سایر کتابخانه‌های کمکی

## نصب و راه‌اندازی

1. کلون کردن مخزن:
    ```bash
    git clone <repository-url>
    cd supermarket
    ```

2. ساخت و فعال‌سازی محیط مجازی:
    ```bash
    python -m venv venv
    source venv/bin/activate   # لینوکس / مک
    venv\Scripts\activate      # ویندوز
    ```

3. نصب پیش‌نیازها:
    ```bash
    pip install -r requirements.txt
    ```

4. تنظیم اتصال به دیتابیس در `settings.py`  

5. اجرای مهاجرت‌ها:
    ```bash
    python manage.py migrate
    ```

6. اجرای سرور توسعه:
    ```bash
    python manage.py runserver
    ```

## اجرای تست‌ها

برای اجرای تست‌های هر اپلیکیشن به صورت جداگانه، از دستور زیر استفاده کنید:

```bash
python manage.py test apps.<appname>.tests
