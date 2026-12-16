<h1 align="center">🍽️ Food Ordering System</h1>

<!-- repo-badges:start -->
<p align="center">
  <a href="https://hits.sh/github.com/power0matin/Food-ordering/"><img src="https://hits.sh/github.com/power0matin/Food-ordering.svg?style=flat-square&amp;label=Views&amp;labelColor=18181B&amp;color=0EA5E9&amp;logo=github" alt="Repository Views"/></a>
  <a href="https://github.com/power0matin/Food-ordering/stargazers"><img src="https://img.shields.io/github/stars/power0matin/Food-ordering?style=flat-square&amp;label=Stars&amp;labelColor=18181B&amp;color=F59E0B&amp;logo=github&amp;logoColor=white" alt="GitHub Stars"/></a>
  <a href="https://github.com/power0matin/Food-ordering/forks"><img src="https://img.shields.io/github/forks/power0matin/Food-ordering?style=flat-square&amp;label=Forks&amp;labelColor=18181B&amp;color=6366F1&amp;logo=github&amp;logoColor=white" alt="GitHub Forks"/></a>
  <a href="https://github.com/power0matin/Food-ordering/issues"><img src="https://img.shields.io/github/issues/power0matin/Food-ordering?style=flat-square&amp;label=Issues&amp;labelColor=18181B&amp;color=22C55E&amp;logo=github&amp;logoColor=white" alt="GitHub Issues"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/power0matin/Food-ordering?style=flat-square&amp;label=License&amp;labelColor=18181B&amp;color=EF4444&amp;logo=github&amp;logoColor=white" alt="GitHub License"/></a>
</p>
<!-- repo-badges:end -->

<p align="center">
  <a href="#"><img src="https://img.shields.io/github/stars/power0matin/Food-ordering?style=flat&labelColor=333333&logoColor=E7E7E7&color=EEAA00&label=Stars&logo=github" alt="Stars badge" /></a>
  <a href="#"><img src="https://img.shields.io/github/repo-size/power0matin/Food-ordering?style=flat&labelColor=333333&logoColor=E7E7E7&color=007BFF&label=Repo%20Size&logo=github" alt="Repo size badge" /></a>
</p>

این پروژه یک **سیستم سفارش غذا** است که به کاربران امکان می‌دهد غذا و نوشیدنی‌های مختلف را سفارش دهند.
این سیستم شامل بخش‌های مدیریت مشتریان، غذاها، نوشیدنی‌ها، سفارشات، پرداخت‌ها و میزها می‌باشد.

<p align="center">
  <a href="https://matinshahabadi.ir/projects/food-ordering/"><img src="https://img.shields.io/badge/Portfolio-View%20project-0EA5E9?style=for-the-badge&amp;logo=googlechrome&amp;logoColor=white" alt="View project on Matin Shahabadi's portfolio"></a>
</p>

## 🧭 ساختار پروژه

پروژه به چند بخش اصلی تقسیم شده است:

### 📦 مدل‌ها (`model/`)

شامل تعاریف مدل‌های داده‌ای:

* `admin.py` — مدیریت اطلاعات مدیران سیستم
* `customer.py` — مدیریت اطلاعات مشتریان
* `food.py` — مدیریت اطلاعات غذاها
* `drink.py` — مدیریت اطلاعات نوشیدنی‌ها
* `order.py` — مدیریت سفارشات مشتریان
* `payment.py` — مدیریت پرداخت‌ها
* `table.py` — مدیریت اطلاعات میزها

### 🗃️ مخزن‌ها (`repository/`)

شامل پیاده‌سازی CRUD عمومی در یک فایل برای تمامی مدل‌ها:

* `crud_repository.py` — مخزن عمومی برای تمامی مدل‌ها

### 🧠 کنترلرها (`controller/`)

شامل منطق کنترل و مدیریت درخواست‌ها:

* `admin_controller.py` — کنترل و مدیریت مدیران
* `customer_controller.py` — کنترل و مدیریت مشتریان
* `food_controller.py` — کنترل و مدیریت غذاها
* `drink_controller.py` — کنترل و مدیریت نوشیدنی‌ها
* `order_controller.py` — کنترل و مدیریت سفارشات
* `payment_controller.py` — کنترل و مدیریت پرداخت‌ها
* `table_controller.py` — کنترل و مدیریت میزها

### 🧾 لایه خدمات (`service/`)

شامل منطق کسب‌وکار و پردازش داده‌ها:

* `admin_service.py` — سرویس مربوط به مدیران
* `customer_service.py` — سرویس مربوط به مشتریان
* `food_service.py` — سرویس مربوط به غذاها
* `drink_service.py` — سرویس مربوط به نوشیدنی‌ها
* `order_service.py` — سرویس مربوط به سفارشات
* `payment_service.py` — سرویس مربوط به پرداخت‌ها
* `table_service.py` — سرویس مربوط به میزها

### 🖼️ توسعه رابط کاربری (`app.py`)

پیاده‌سازی **رابط کاربری گرافیکی** با استفاده از Tkinter.

## 👥 ساختار تیم

* **متین شاه‌آبادی** — مدیریت مدیران، مسئولیت کلی پروژه و مدیریت GitHub
* **آیدا شمس** — مدیریت مشتریان
* **بردیا زاغری** — مدیریت غذاها
* **مینا رضایی** — مدیریت نوشیدنی‌ها
* **امیر شایان امامی‌پور** — مدیریت سفارشات
* **زهرا خسروی** — مدیریت پرداخت‌ها
* **مهربد مهربانی** — مدیریت میزها

## 🧪 تست و نگهداری

* ✅ تست کلی برنامه (جریان کامل سفارش) باید انجام شود.
* 🐞 خطاها و مشکلات شناسایی و رفع شوند.
* 🧭 بهبودهای لازم در رابط کاربری و تجربه کاربری صورت گیرد.

## 📬 Contact

**Matin Shahabadi (متین شاه‌آبادی / متین شاه آبادی)**

* Website: [matinshahabadi.ir](https://matinshahabadi.ir)
* Email: [me@matinshahabadi.ir](mailto:me@matinshahabadi.ir)
* GitHub: [power0matin](https://github.com/power0matin)
* LinkedIn: [matin-shahabadi](https://www.linkedin.com/in/matin-shahabadi)

<p align="center">
  <b>If this helped you, consider giving it a star!</b><br>
  <sub>Your support keeps the project alive and helps others find it.</sub>
</p>

<!-- Copy-paste in your Readme.md file -->
<p align="center">
  <a href="https://next.ossinsight.io/widgets/official/analyze-repo-stars-history?repo_id=868486879" target="_blank" style="display: block" align="center">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://next.ossinsight.io/widgets/official/analyze-repo-stars-history/thumbnail.png?repo_id=868486879&amp;image_size=auto&amp;color_scheme=dark" width="721" height="auto">
      <img alt="Star History of power0matin/Food-ordering" src="https://next.ossinsight.io/widgets/official/analyze-repo-stars-history/thumbnail.png?repo_id=868486879&amp;image_size=auto&amp;color_scheme=light" width="721" height="auto">
    </picture>
  </a>
</p>

<!-- Made with [OSS Insight](https://ossinsight.io/) -->

<p align="center">
  Created by <a href="https://github.com/power0matin">power0matin</a>
</p>


## Database and credential safety

The application no longer drops or recreates the database at startup. Create the MySQL database and a least-privilege application user first, then set `DATABASE_URL` (see `.env.example`). If you use the example file from a POSIX shell, load it with `set -a; . ./.env; set +a`. Do not use the MySQL root account for the application.

For an existing database, back it up and apply `migrations/2026-12-13-widen-password-columns.sql` first. Then run `PYTHONPATH=. python migrations/hash_legacy_passwords.py --dry-run` to review the number of legacy values, and run it without `--dry-run` to hash every existing plaintext password. The script is idempotent and does not print password contents. New passwords are hashed immediately; legacy plaintext verification remains as a compatibility fallback until the migration is confirmed complete. Password values are redacted from model tuples and representations.

Startup only creates missing tables with SQLAlchemy `create_all`; it never drops a database or inserts hard-coded sample users. Database creation, migrations, and any initial administrator provisioning must be deliberate operator actions.
