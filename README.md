# 🎬 Telegram Kino Tarqatuvchi Bot

Telegram uchun kino tarqatuvchi bot. Admin kinolarni qo'sha oladi, foydalanuvchilar esa raqam orqali olishlari mumkin.

## 📋 Talab qilinganlar

- Python 3.8+
- Telegram Bot Token (@BotFather dan)
- Admin ID (@userinfobot dan)
- Telegram Kanal ID

## 📁 Fayl Tuzilishi

```
movie-bot/
├── .env                  # 🔐 Sozlamalar (Git ga yuklanmaydi)
├── .env.example          # 📋 Naqsh
├── .gitignore            # Git chetlantirish
├── config.py             # ⚙️ Konfiguratsiya
├── main.py               # 🤖 Bot asosiy kod
├── requirements.txt      # 📦 Kutubxonalar
├── movies.json           # 📊 Kinolar (avtomatik)
└── README.md             # 📖 Bu fayl
```

## 🚀 Tayyorgarlik

### 1️⃣ Loyahani klonlash
```bash
git clone <repo>
cd movie-bot
```

### 2️⃣ Virtual muhit
```bash
# Linux/Mac:
python3 -m venv venv
source venv/bin/activate

# Windows:
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 4️⃣ .env fayli yaratish
```bash
cp .env.example .env
```

### 5️⃣ .env ni to'ldirish
```
BOT_TOKEN=1234567890:ABCDEFGHijklmnopqrstuvwxyz...
ADMIN_ID=987654321
CHANNEL_ID=-100987654321
MOVIES_FILE=movies.json
```

### 6️⃣ Botni ishga tushirish
```bash
python main.py
```

---

## 👤 Admin Komandalar

### 📹 Kino qo'shish

Video yuboring, caption formatida:
```
15
Dune: Ikkinchi qism
2024
Fantastika
Full HD 1080p
Paul Atreides jangnoma davomi...
```

**Natija:**
- ✅ Kino saqlandi (ID: 15)
- ✅ Kanalga yuborildi

### 🗑️ /delete [raqam]

```
/delete 15
```
- ✅ Kino o'chirildi

### ℹ️ /help
Bot komandalarini ko'rish

---

## 👥 Foydalanuvchi Komandalar

### 📺 Kino olish

Raqamni yuboring:
```
15
```
yoki
```
#15
```

**Natija:**
- 📹 Video yu boriladi
- 📝 Caption bilan

### ℹ️ /help
Yordam ko'rish

### 👋 /start
Botni boshlash

---

## 📝 Caption Format (ZARUR)

```
[Kino raqami]
[Kino nomi]
[Yil]
[Janr]
[Sifat/Kualiteti]
[Tavsif]
```

**Misollar:**

```
1
Inception
2010
Bilim kurash Fantastika
1080p BluRay
Cobb o'z fikrlarini boshqa shaxsning fikriga kiritmoqchi...
```

```
42
Avengers: Endgame
2019
Fantastika/Aksyon
4K Ultra HD
Avengers Thanos bilan oxirgi jangga kirishadilar...
```

---

## 🔐 Xavfsizlik

- ❌ **`.env`** - Git ga yuklanmaydi
- ❌ **`movies.json`** - Git ga yuklanmaydi
- ✅ **`.env.example`** - Git ga yuklanadi (namuna uchun)
- ✅ **`.gitignore`** - salomat fayllarni chetlantiradi

---

## 🛠️ Ishlash Mexanizmi

1. **Video qabuli (Admin)**
   - Admin video + caption yubora
   - Bot file_id saqla
   - Kanalga jonatliy yuboradi

2. **Kino olish (Foydalanuvchi)**
   - Foydalanuvchi raqam yubora
   - Bot file_id orqali videoni yuboradi
   - Caption bilan birga

3. **O'chirish (Admin)**
   - Admin `/delete [raqam]` yubora
   - Bot kinoni o'chiradi

---

## 📚 Kutubxonalar

- **python-telegram-bot** - Telegram API
- **python-dotenv** - .env fayni o'qish

---

## 🐛 Troubleshooting

### Bot javob bermayapti
- `BOT_TOKEN` to'g'ri ekanligini tekshiring
- Bot @BotFather dan mavjud ekanligini tekshiring
- Python ishlamoqda ekanligini tekshiring

### Video kelmaypti
- CHANNEL_ID to'g'ri ekanligini tekshiring
- Bot kanalga admin ekanligini tekshiring

### .env topilmasa
```bash
cp .env.example .env
# So'ng qiymatlarni kiriting
```

---

## 📞 Yordam

Ishlash uchun `/help` buyrug'ini yuboring

---

## 📄 Litsenziya

MIT Litsenziyasi

**Yaratuvchi:** Siz  
**Tarix:** 2024  
**Versiya:** 1.0.0