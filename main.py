"""
main.py - Kino va anime tarqatuvchi bot (JSON asosida)
"""
import json
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
    ContextTypes
)
from config import BOT_TOKEN, ADMIN_ID, CHANNEL_ID

MOVIES_FILE = "movies.json"

# ==================== JSON YORDAMCHI FUNKSIYALAR ====================

def load_movies():
    if not os.path.exists(MOVIES_FILE):
        return {}
    with open(MOVIES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_movies(data):
    with open(MOVIES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def format_kino_id(text: str) -> str:
    return text.strip().replace("#", "")

# ==================== /START /HELP ====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Xush kelibsiz!\n\n"
        "🎬 Kino raqamini yuboring (01, 02 ...)\n"
        "/help - yordam"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id == ADMIN_ID:
        await update.message.reply_text(
            "🔑 ADMIN\n\n"
            "📹 Video yuboring + caption:\n"
            "[kino_id]\n[qism]\n[nomi]\n[yil]\n[janr]\n[sifat]\n\n"
            "🖼 Poster qo‘yish:\n"
            "/poster 01 → keyin rasm yuboring\n\n"
            "/delete 01"
        )
    else:
        await update.message.reply_text(
            "🎬 Kino raqamini yuboring\n"
            "Masalan: 01"
        )

# ==================== POSTER QO‘YISH ====================

POSTER_WAIT = {}

async def poster_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return

    if not context.args:
        return await update.message.reply_text("❌ Format: /poster 01")

    kino_id = format_kino_id(context.args[0])
    POSTER_WAIT[update.message.from_user.id] = kino_id
    await update.message.reply_text(f"🖼 Kino #{kino_id} uchun rasm yuboring")

async def handle_poster_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    if user_id != ADMIN_ID or user_id not in POSTER_WAIT:
        return

    kino_id = POSTER_WAIT.pop(user_id)
    poster_id = update.message.photo[-1].file_id

    data = load_movies()
    if kino_id not in data:
        data[kino_id] = {"qismlar": {}}

    data[kino_id]["poster_id"] = poster_id
    save_movies(data)

    await update.message.reply_text(f"✅ Kino #{kino_id} uchun poster saqlandi")

# ==================== VIDEO QABULI (ADMIN) ====================

async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return

    if not update.message.caption:
        return await update.message.reply_text("❌ Caption yo‘q")

    lines = update.message.caption.split("\n")
    if len(lines) < 6:
        return await update.message.reply_text("❌ 6 qator shart")

    kino_id = format_kino_id(lines[0])
    qism = lines[1]
    nomi, yil, janr, sifat = lines[2:6]

    file_id = update.message.video.file_id
    data = load_movies()

    if kino_id not in data:
        data[kino_id] = {
            "nomi": nomi,
            "yil": yil,
            "janr": janr,
            "sifat": sifat,
            "qismlar": {}
        }

    data[kino_id]["qismlar"][qism] = file_id
    save_movies(data)

    await context.bot.send_video(
        chat_id=CHANNEL_ID,
        video=file_id,
        caption=f"🎬 {nomi}\n▶️ Qism: {qism}"
    )

    await update.message.reply_text(f"✅ #{kino_id} | {qism}-qism qo‘shildi")

# ==================== USER KINO RAQAMI ====================

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kino_id = format_kino_id(update.message.text)
    data = load_movies()

    if kino_id not in data:
        return await update.message.reply_text("❌ Kino topilmadi")

    anime = data[kino_id]

    info = (
        f"🎬 <b>{anime.get('nomi','')}</b>\n"
        f"📆 {anime.get('yil','')}\n"
        f"🎭 {anime.get('janr','')}\n"
        f"📀 {anime.get('sifat','')}\n\n"
        f"▶️ Qismlar: {len(anime['qismlar'])}"
    )

    buttons, row = [], []
    for q in sorted(anime["qismlar"], key=int):
        row.append(
            InlineKeyboardButton(f"#{q}", callback_data=f"{kino_id}|{q}")
        )
        if len(row) == 4:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)

    markup = InlineKeyboardMarkup(buttons)

    poster_id = anime.get("poster_id")
    if poster_id:
        await context.bot.send_photo(
            chat_id=update.message.chat_id,
            photo=poster_id,
            caption=info,
            reply_markup=markup,
            parse_mode="HTML"
        )
    else:
        await update.message.reply_text(info, reply_markup=markup, parse_mode="HTML")

# ==================== QISM TUGMASI ====================

async def handle_episode_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    kino_id, qism = query.data.split("|")
    data = load_movies()

    file_id = data[kino_id]["qismlar"].get(qism)
    if not file_id:
        return

    await context.bot.send_video(
        chat_id=query.from_user.id,
        video=file_id,
        caption=f"▶️ {qism}-qism"
    )

# ==================== DELETE ====================

async def delete_anime(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return

    kino_id = format_kino_id(context.args[0])
    data = load_movies()

    if kino_id in data:
        del data[kino_id]
        save_movies(data)
        await update.message.reply_text("✅ O‘chirildi")
    else:
        await update.message.reply_text("❌ Topilmadi")

# ==================== RUN ====================

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("poster", poster_command))
    app.add_handler(CommandHandler("delete", delete_anime))

    app.add_handler(MessageHandler(filters.PHOTO, handle_poster_photo))
    app.add_handler(MessageHandler(filters.VIDEO, handle_video))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.add_handler(CallbackQueryHandler(handle_episode_button))

    print("🤖 Bot ishlayapti...")
    app.run_polling()

if __name__ == "__main__":
    main()
