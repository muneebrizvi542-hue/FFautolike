import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN set nahi hai")

bot = telebot.TeleBot(TOKEN)

VALID_REGIONS = {"pk", "ind", "bd", "br", "id", "sg", "me", "th", "vn"}

@bot.message_handler(commands=["likes"])
def likes(message):
    parts = message.text.split()

    if len(parts) != 3:
        bot.reply_to(message, "Format:\n/likes region uid\n\nExample:\n/likes pk 567533678")
        return

    region = parts[1].lower()
    uid = parts[2]

    if region not in VALID_REGIONS:
        bot.reply_to(message, "❌ Region valid nahi.\nPK, IND, BD, BR, ID, SG, ME, TH, VN")
        return

    if not uid.isdigit():
        bot.reply_to(message, "❌ UID numbers mein likhein.")
        return

    bot.reply_to(
        message,
        f"✅ Request received!\n🌍 Region: {region.upper()}\n🆔 UID: {uid}\n⏳ API connection abhi pending hai."
    )

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Free Fire Likes Bot\n\nUse:\n/likes region uid")

bot.infinity_polling()
