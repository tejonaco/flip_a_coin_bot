import logging
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler
from env import TOKEN

# --- LOGGING SETUP ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

HEADS = "heads.png"
TAILS = "tails.png"


async def flip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles the /flip command.
    Randomly selects a sticker (Heads or Tails) and sends it.
    """
    outcome = random.choice([HEADS, TAILS])

    # Send the sticker
    # We use a try-except block to catch invalid file_id errors
    try:
        await update.message.reply_sticker(sticker=outcome)
    except Exception as e:
        await update.message.reply_text(
            f"Error sending sticker. Check IDs in code.\nError: {e}"
        )


if __name__ == "__main__":
    # Build the application
    application = ApplicationBuilder().token(TOKEN).build()

    # Register handlers
    application.add_handler(CommandHandler("flip", flip))

    # Run the bot
    print("Bot is running...")
    application.run_polling()
