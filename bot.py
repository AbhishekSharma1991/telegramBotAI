from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

from rag import generate_answer

TOKEN = "8898804137:AAF_YfpCHfEd8CQe2EW6BsaMaemU58XMg3A"

# --------------------------------
# /help
# --------------------------------

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = """
Available Commands:

/ask <question> - Ask questions from knowledge base

/help - Show instructions
"""

    await update.message.reply_text(message)

# --------------------------------
# /ask
# --------------------------------

async def ask_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = " ".join(context.args)

    if not query:

        await update.message.reply_text(
            "Please provide a question."
        )

        return

    answer = generate_answer(query)

    await update.message.reply_text(answer)

# --------------------------------
# Start bot
# --------------------------------

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("ask", ask_command))

print("Bot running...")

app.run_polling()