import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import google.generativeai as genai

# Load environment variables
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=GOOGLE_API_KEY)

# Debug: List available models
try:
    print("Available models:")
    for model_info in genai.list_models():
        if 'generateContent' in model_info.supported_generation_methods:
            print(f"- {model_info.name}")
except Exception as e:
    print(f"Error listing models: {e}")

model = genai.GenerativeModel("gemini-1.5-pro")  # Latest stable model

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Hi! I’m your Gemini chatbot. Ask me anything!")

# Chat handler
async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    try:
        response = model.generate_content(user_message)
        bot_reply = response.text.strip()
    except Exception as e:
        bot_reply = f"⚠️ Error: {e}"

    await update.message.reply_text(bot_reply)

# Main
def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    print("🚀 Gemini bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
