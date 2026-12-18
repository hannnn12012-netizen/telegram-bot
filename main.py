from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import os

TOKEN = os.environ.get(“BOT_TOKEN”)

if not TOKEN:
raise RuntimeError(“BOT_TOKEN is not set!”)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(“سلام! به Peakshop خوش آمدید.”)

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
await update.message.reply_text(update.message.text)

def main():
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
print("Peakshop is running...")
app.run_polling()

if name == “main”:
main()
