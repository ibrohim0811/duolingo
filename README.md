# Django Auth loyihasi

Django'da ro'yxatdan o'tish, tizimga kirish, chiqish va shaxsiy kabinetni o'rgatuvchi o'quv loyihasi. Foydalanuvchi modeli maxsus (`Users`) bo'lib, unga takrorlanmas telefon raqami qo'shilgan.

> **Muhim:** loyihaning hozirgi kodi ishga tushmaydi. Avval [Tuzatishlar](#tuzatishlar) bo'limini bajaring.

## Texnologiyalar

- Python 3.12+
- Django 6.1.4
- SQLite
- Django shablonlari (HTML)

## Loyiha tuzilishi

```
auth-1/
├── manage.py
├── requirements.txt
├── db.sqlite3              # ma'lumotlar bazasi
├── readme.html             # parollarni xavfsiz saqlash bo'yicha qo'llanma sahifasi
├── root/                   # loyiha sozlamalari
│   ├── settings.py
│   ├── urls.py             # ishlatiladigan asosiy yo'llar
│   ├── asgi.py
│   └── wsgi.py
├── apps/                   # asosiy ilova
│   ├── models.py           # Users modeli
│   ├── forms.py            # RegisterForm, LoginForm
│   ├── views.py            # sahifalar mantig'i
│   ├── urls.py             # hozircha ulanmagan
│   └── migrations/
└── templates/
    ├── base.html
    ├── home.html
    ├── register.html
    ├── dashboard.html
    └── registration/login.html
```

## Sahifalar

| Manzil | Vazifasi | Kim ko'radi |
|---|---|---|
| `/` | Bosh sahifa | Hamma |
| `/register/` | Ro'yxatdan o'tish | Hamma |
| `/login/` | Kirish (Django `LoginView`) | Hamma |
| `/logout/` | Chiqish (faqat POST) | Kirgan foydalanuvchi |
| `/dashboard/` | Shaxsiy kabinet | Kirgan foydalanuvchi (tuzatishdan keyin) |

## Foydalanuvchi modeli

`Users` modeli `AbstractUser`dan meros oladi.

| Maydon | Izoh |
|---|---|
| `first_name` | Ism |
| `last_name` | Familiya |
| `phone_number` | Telefon raqami, takrorlanmas |
| `password` | Xeshlangan holda saqlanadi (`make_password`) |
| `username` | `AbstractUser`dan keladi, kirishda ishlatiladi |

`settings.py` ichida: `AUTH_USER_MODEL = "apps.Users"`.

## Tuzatishlar

### 1. `dashboard_view` yo'q

`root/urls.py` uni chaqiradi, lekin `apps/views.py`da bunday funksiya yo'q. Shu sababli server `AttributeError` beradi. `views.py`ga qo'shing:

```python
@login_required
def dashboard_view(request):
    return render(request, "dashboard.html")
```

### 2. Ikkinchi foydalanuvchi ro'yxatdan o'ta olmaydi

Formada `username` to'ldirilmaydi va bo'sh qoladi. U takrorlanmas bo'lgani uchun ikkinchi ro'yxatdan o'tishda `UNIQUE constraint failed` xatosi chiqadi. Birinchi foydalanuvchi ham kira olmaydi. `apps/forms.py` ichidagi `RegisterForm.save()`ga bitta qator qo'shing:

```python
user.username = user.phone_number
user.password = make_password(self.cleaned_data["password"])
```

Shundan keyin kirish sahifasida **Username** maydoniga telefon raqami yoziladi.

### 3. Eski baza migratsiyaga mos emas

`db.sqlite3` maxsus model qo'shilishidan oldin yaratilgan. `migrate` buyrug'i `InconsistentMigrationHistory` xatosini beradi. O'quv loyihasida bazani o'chirib, qayta yaratish mumkin.

> Diqqat: bazani o'chirsangiz, ichidagi barcha ma'lumotlar yo'qoladi. Kerak bo'lsa, avval nusxa oling.

## Ishga tushirish

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

pip install -r requirements.txt

# eski db.sqlite3 faylini o'chiring (3-tuzatishga qarang)
python manage.py makemigrations apps
python manage.py migrate
python manage.py runserver
```

Brauzerda oching: http://127.0.0.1:8000/

## Sinab ko'rish

1. `/register/` sahifasida ism, familiya, telefon raqami va parol kiriting.
2. `/login/` sahifasida telefon raqami va parol bilan kiring.
3. **Kabinet** sahifasini oching.
4. **Chiqish** tugmasini bosing.

## Yaxshilash mumkin bo'lgan joylar

- `views.py`da `register_view` ikki marta yozilgan. Faqat ikkinchisi ishlaydi, birinchisini o'chirish mumkin.
- `login_view` va `LoginForm` yozilgan, lekin hech qaysi yo'lga ulanmagan. Ulansa, `login.html` shabloni ham kerak bo'ladi.
- `apps/urls.py` loyihaga ulanmagan va `root/urls.py`ni takrorlaydi.
- Ro'yxatdan o'tishda parol kuchliligi tekshirilmaydi (`validate_password` qo'shish mumkin).
- `SECRET_KEY` kodda ochiq turibdi. Haqiqiy loyihada uni `.env` fayliga o'tkazing va `DEBUG = False` qiling.