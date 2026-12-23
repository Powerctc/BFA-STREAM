
import os
import sys
import time
import threading
import logging
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ==============================
# LOGGING
# ==============================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# ==============================
# BOT TOKEN
# ==============================
TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    logger.error("BOT_TOKEN environment variable မရှိပါ!")
    sys.exit(1)

bot = telebot.TeleBot(TOKEN, threaded=False)

BOT_USERNAME = None

# ==============================
# LINKS
# ==============================
FOTMOV_DOWN_URL_4 = "https://t.me/bfastreamtvapk/8"
WEB_DOWN_URL_4 = "https://apk-downloader-theta.vercel.app/"

DIRECT_WATCH_URL_4 = "https://mmfreelive.netlify.app/"
DIRECT2_WATCH_URL_4 = "https://mmfreelive.netlify.app/"

TIKTOK_DOWN_URL_4 = "https://t.me/tknowatermarkdownloader"

ADMIN_GROUP_URL_4 = "https://t.me/addlist/AP4JevHUe7BkMDk1"

ADMIN_FB_URL_4 = (
    "https://apk-downloader-theta.vercel.app/admin-social-accounts.html"
)

TIKTOK_SHOP_URL_4 = "https://vt.tiktok.com/ZS9jeujKenGgm-N6gSJ/"

# ==============================
# BOT USERNAME
# ==============================
def get_bot_username():
    global BOT_USERNAME

    if BOT_USERNAME is None:
        try:
            BOT_USERNAME = bot.get_me().username or ""
            logger.info(f"Bot username: @{BOT_USERNAME}")
        except Exception as e:
            logger.error(f"Username error: {e}")
            BOT_USERNAME = ""

    return BOT_USERNAME


# ==============================
# MAIN MENU
# ==============================
def main_menu():

    markup = InlineKeyboardMarkup(row_width=1)

    markup.add(
        InlineKeyboardButton(
            "📥 BFA STREAM TV Down (Telegram)",
            url=FOTMOV_DOWN_URL_4
        ),

        InlineKeyboardButton(
            "📥 BFA STREAM TV Down (Web)",
            url=WEB_DOWN_URL_4
        ),

        InlineKeyboardButton(
            "🌐 iOS / PC / SMART TV (Server 1)",
            url=DIRECT_WATCH_URL_4
        ),

        InlineKeyboardButton(
            "🌐 iOS / PC / SMART TV (Server 2)",
            url=DIRECT2_WATCH_URL_4
        ),

        InlineKeyboardButton(
            "🎬 TikTok Video Downloader",
            url=TIKTOK_DOWN_URL_4
        ),

        InlineKeyboardButton(
            "🇹🇭 TikTok SHOP",
            url=TIKTOK_SHOP_URL_4
        ),

        InlineKeyboardButton(
            "👥 Admin Group / Channel",
            url=ADMIN_GROUP_URL_4
        ),

        InlineKeyboardButton(
            "👤 Admin Social Accounts",
            url=ADMIN_FB_URL_4
        )
    )

    return markup


# ==============================
# START / HELP
# ==============================
@bot.message_handler(commands=["start", "help"])
def send_welcome(message):

    try:

        welcome_text = (
            "👋 *မင်္ဂလာပါ သယ်ရင်းရေ...*\n\n"
            "🚀 *BFA STREAM TV Official Bot* မှ "
            "ကြိုဆိုပါတယ်ဗျာ။ ❤️\n\n"
            "အောက်ပါ ခလုတ်များကို နှိပ်ပြီး "
            "အသုံးပြုနိုင်ပါပြီ။ 👇"
        )

        bot.send_message(
            message.chat.id,
            welcome_text,
            parse_mode="Markdown",
            reply_markup=main_menu(),
            disable_web_page_preview=True
        )

        logger.info(
            f"Start command: user_id={message.from_user.id}"
        )

    except Exception as e:
        logger.error(f"Welcome error: {e}")


# ==============================
# GROUP NEW MEMBER WELCOME
# ==============================
@bot.message_handler(content_types=["new_chat_members"])
def welcome_new_member(message):

    for new_member in message.new_chat_members:

        if new_member.is_bot:
            continue

        try:

            first_name = new_member.first_name or "သယ်ရင်း"

            welcome_text = (
                f"👋 မင်္ဂလာပါ {first_name} ရေ!\n\n"
                "❤️ BFA STREAM TV Group မှ "
                "လှိုက်လှဲစွာ ကြိုဆိုပါတယ်ဗျာ။\n\n"
                "အောက်ပါဝန်ဆောင်မှုများကို "
                "အသုံးပြုနိုင်ပါတယ်။ ✨"
            )

            markup = InlineKeyboardMarkup(row_width=1)

            markup.add(
                InlineKeyboardButton(
                    "📥 BFA STREAM TV DOWNLOAD",
                    url=FOTMOV_DOWN_URL_4
                ),

                InlineKeyboardButton(
                    "🌐 တိုက်ရိုက်ကြည့်ရန်",
                    url=DIRECT_WATCH_URL_4
                ),

                InlineKeyboardButton(
                    "🎬 TikTok Video Downloader",
                    url=TIKTOK_DOWN_URL_4
                ),

                InlineKeyboardButton(
                    "🇹🇭 TikTok SHOP",
                    url=TIKTOK_SHOP_URL_4
                )
            )

            username = get_bot_username()

            if username:

                markup.add(
                    InlineKeyboardButton(
                        "🤖 Bot စတင်ရန်",
                        url=f"https://t.me/{username}?start=start"
                    )
                )

            sent_msg = bot.send_message(
                message.chat.id,
                welcome_text,
                reply_markup=markup,
                disable_web_page_preview=True
            )

            # Delete welcome message after 60 seconds
            def delete_msg(chat_id, message_id):

                time.sleep(60)

                try:
                    bot.delete_message(chat_id, message_id)

                except Exception as e:
                    logger.warning(
                        f"Delete message failed: {e}"
                    )

            threading.Thread(
                target=delete_msg,
                args=(
                    message.chat.id,
                    sent_msg.message_id
                ),
                daemon=True
            ).start()

            logger.info(
                f"New member welcomed: {new_member.id}"
            )

        except Exception as e:
            logger.error(f"New member error: {e}")


# ==============================
# OTHER PRIVATE MESSAGES
# ==============================
@bot.message_handler(func=lambda message: True)
def handle_all_other_messages(message):

    try:

        if (
            message.chat.type == "private"
            and message.content_type == "text"
        ):

            bot.reply_to(
                message,
                "💡 BFA STREAM TV ဝန်ဆောင်မှုများ "
                "ရယူရန်အတွက် /start ဟု နှိပ်ပေးပါ သယ်ရင်း။ ❤️"
            )

    except Exception as e:
        logger.error(f"Message handler error: {e}")


# ==============================
# BOT RUNNER
# ==============================
if __name__ == "__main__":

    logger.info("🚀 BFA STREAM TV Bot Starting...")

    while True:

        try:

            bot.remove_webhook()

            logger.info("✅ Webhook removed.")
            logger.info("🤖 Bot is running with Long Polling...")

            bot.infinity_polling(
                skip_pending=True,
                timeout=70,
                long_polling_timeout=60
            )

        except KeyboardInterrupt:

            logger.info("Bot stopped manually.")
            break

        except Exception as e:

            logger.exception(
                f"⚠️ Polling error: {e}"
            )

            logger.info("Restarting in 5 seconds...")

            time.sleep(5)
