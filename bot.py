import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp

# ඔබේ Bot Token එක මෙතනට දාන්න
BOT_TOKEN = "8682931196:AAEB0gUf9yTPZEsvNJqo-1X-b3jzXpdCiQc"

# බොට් Start කළාම එන මැසේජ් එක
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 ආයුබෝවන්! මට TikTok, Facebook, Instagram වීඩියෝ ඩවුන්ලෝඩ් කරන්න පුළුවන්.\n\n"
        "වීඩියෝ ලින්ක් එක මට එවන්න..."
    )

# වීඩියෝ ඩවුන්ලෝඩ් කරන කොටස
async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    status_msg = await update.message.reply_text("⏳ වීඩියෝ එක ඩවුන්ලෝඩ් කරමින් පවතී. කරුණාකර රැඳී සිටින්න...")

    try:
        # වීඩියෝ එක ඩවුන්ලෝඩ් කරන්න yt-dlp සැකසුම්
        ydl_opts = {
            'format': 'best',
            'outtmpl': 'video.%(ext)s',  # වීඩියෝ එක තාවකාලිකව සේව් කරන නම
            'quiet': True,
        }

        # වීඩියෝ එක ඩවුන්ලෝඩ් කිරීම
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            video_file = ydl.prepare_filename(info)

        # ඩවුන්ලෝඩ් වුන වීඩියෝ එක යූසර්ට යැවීම
        await update.message.reply_video(video=open(video_file, 'rb'))
        
        # තාවකාලිකව සේව් වුන ෆයිල් එක මකා දැමීම (Storage පිරෙන එක නවත්තන්න)
        os.remove(video_file)
        await status_msg.delete()

    except Exception as e:
        await status_msg.edit_text(f"❌ සමාවන්න, වීඩියෝ එක ඩවුන්ලෝඩ් කිරීමට නොහැකි විය.\n\nError: {str(e)}")

# ප්‍රධාන කොටස
if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # කමාන්ඩ්ස් සහ මැසේජ් හැන්ඩ්ලර්ස්
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_video))

    print("🤖 බොට් වැඩ කරමින් පවතී...")
    app.run_polling()