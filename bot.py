import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

ADMIN_ID = 8668592034
BOT_TOKEN = "8614621118:AAF6Ryi-1xB2Ii0MgdYHp1CCxz7KyCpFbt8"

dice_sequence = [1, 2, 3, 4, 5, 6]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    if update.effective_chat.type != "private":
        return
    await update.message.reply_text("✅ Bot is active.")

async def set_dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global dice_sequence

    if update.effective_user.id != ADMIN_ID:
        return
    if update.effective_chat.type != "private":
        return

    try:
        values = list(map(int, context.args))
        if len(values) != 6 or any(v < 1 or v > 6 for v in values):
            await update.message.reply_text("Enter 6 numbers (1-6)")
            return

        dice_sequence = values
        await update.message.reply_text(f"✅ Sequence set: {dice_sequence}")

    except:
        await update.message.reply_text("Invalid input!")

async def roll(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("🎲 Rolling dice...\n")

    for i, value in enumerate(dice_sequence):
        await asyncio.sleep(1.5)
        await msg.edit_text(msg.text + f"\nDice {i+1}: {value}")

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("setdice", set_dice))
app.add_handler(CommandHandler("roll", roll))

app.run_polling()
