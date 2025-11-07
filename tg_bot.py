from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# ---------- TOKEN VA ADMIN ID ----------
TOKEN = "8540494741:AAEYR8I7ts4HdbyM--5te9OpXaI7DxZ40qs"
ADMIN_ID = 7376786974  # o'zing Telegram ID-ing

# ---------- MA'LUMOT UCHUN DICTIONARY ----------
questions = {}  # foydalanuvchi savollarini saqlash
ratings = {}    # foydalanuvchi baholarini saqlash

# ---------- IELTS ENG KO‘P ISHLATILADIGAN SO‘ZLAR BLOKLARDA ----------
ielts_blocks = [
    """📘 important → significant, crucial, essential → muhim, zarur
📘 good → excellent, great, positive → yaxshi, foydali
📘 bad → poor, negative, harmful → yomon, salbiy
📘 big → large, huge, massive → katta, ulkan
📘 small → tiny, little, minor → kichik, oz
📘 happy → glad, joyful, pleased → xursand, quvnoq
📘 sad → unhappy, miserable, sorrowful → qayg‘uli, xafa
📘 fast → quick, rapid, swift → tez, jadal
📘 slow → sluggish, unhurried, leisurely → sekin, asta
📘 easy → simple, straightforward, effortless → oson, sodda
📘 difficult → hard, challenging, tough → qiyin, murakkab
📘 smart → clever, intelligent, bright → aqlli, dono
📘 stupid → dumb, foolish, silly → ahmoq, bexush
📘 strong → powerful, sturdy, robust → kuchli, mustahkam
📘 weak → fragile, feeble, delicate → zaif, mo‘rt
📘 beautiful → attractive, lovely, stunning → chiroyli, go‘zal
📘 ugly → unattractive, hideous, unsightly → xunuk, jirkanch
📘 love → adore, cherish, appreciate → sevmoq, qadrlamoq
📘 hate → despise, dislike, detest → nafrat qilmoq, yoqtirmaslik
📘 like → enjoy, appreciate, prefer → yoqtirmoq, qadrlamoq""",
    """📘 need → require, demand, want → kerak, talab qilmoq
📘 want → desire, wish, crave → xohlamoq, istamoq
📘 find → discover, locate, detect → topmoq, aniqlamoq
📘 look → glance, stare, observe → qaramoq, nazar solmoq
📘 say → state, declare, express → aytmoq, bildirmoq
📘 tell → inform, notify, advise → aytmoq, xabar bermoq
📘 ask → inquire, request, question → so‘ramoq, iltimos qilmoq
📘 give → provide, offer, grant → berish, taqdim etmoq
📘 take → grab, obtain, accept → olmoq, qo‘lga kiritmoq
📘 make → create, produce, generate → qilmoq, yaratmoq
📘 do → perform, execute, accomplish → qilmoq, bajarish
📘 go → move, proceed, travel → borish, harakat qilmoq
📘 come → arrive, approach, reach → kelmoq, yetib kelmoq
📘 think → consider, reflect, believe → o‘ylamoq, fikrlamoq
📘 know → understand, realize, comprehend → bilmoq, tushunmoq
📘 learn → study, acquire, grasp → o‘rganmoq, egallamoq
📘 use → employ, utilize, apply → ishlatmoq, qo‘llamoq
📘 try → attempt, endeavor, strive → urinmoq, harakat qilmoq
📘 help → assist, aid, support → yordam bermoq, ko‘maklashmoq
📘 work → labor, operate, function → ishlamoq, harakat qilmoq""",
    """📘 play → perform, engage, act → o‘ynamoq, ishtirok etmoq
📘 watch → observe, monitor, view → tomosha qilmoq, kuzatmoq
📘 read → peruse, study, examine → o‘qimoq, nazar solmoq
📘 write → compose, record, note → yozmoq, qayd qilmoq
📘 speak → talk, converse, communicate → gapirmoq, so‘zlamoq
📘 listen → hear, attend, heed → tinglamoq, e’tibor bermoq
📘 feel → sense, perceive, experience → his qilmoq, sezmoq
📘 see → view, notice, perceive → ko‘rmoq, sezmoq
📘 accept → agree, approve, acknowledge → qabul qilmoq, tasdiqlamoq
📘 believe → trust, rely, consider → ishonmoq, hisoblamoq
📘 change → alter, modify, transform → o‘zgartirmoq, o‘zgarmoq
📘 choose → select, pick, opt → tanlamoq, belgilamoq
📘 continue → persist, proceed, carry on → davom etmoq, davom qilmoq
📘 decide → determine, resolve, conclude → qaror qilmoq, hal qilmoq
📘 develop → evolve, improve, grow → rivojlanmoq, o‘smoq
📘 explain → clarify, describe, illustrate → tushuntirmoq, izohlash
📘 express → convey, articulate, communicate → ifoda qilmoq, bildirmoq
📘 follow → pursue, adhere, obey → ergashmoq, amal qilmoq
📘 get → obtain, receive, acquire → olish, qo‘lga kiritmoq
📘 give → provide, offer, grant → berish, taqdim etmoq""",
    """📘 go → move, proceed, travel → borish, harakat qilmoq
📘 happen → occur, take place, arise → sodir bo‘lmoq, yuz bermoq
📘 hold → grasp, clutch, grip → ushlamoq, tutmoq
📘 keep → retain, maintain, preserve → saqlamoq, ushlab turmoq
📘 know → understand, realize, comprehend → bilmoq, tushunmoq
📘 leave → depart, exit, go away → tark etmoq, chiqib ketmoq
📘 let → allow, permit, enable → ruxsat bermoq, imkon yaratmoq
📘 like → enjoy, appreciate, prefer → yoqtirmoq, qadrlamoq
📘 live → reside, dwell, exist → yashamoq, istiqomat qilmoq
📘 look → glance, observe, notice → qaramoq, nazar solmoq
📘 love → adore, cherish, appreciate → sevmoq, qadrlamoq
📘 mean → signify, imply, intend → anglatmoq, ma’no bermoq
📘 move → shift, relocate, budge → harakat qilmoq, ko‘chmoq
📘 need → require, demand, want → kerak, talab qilmoq
📘 offer → present, provide, propose → taklif qilmoq, taqdim etmoq
📘 open → uncover, reveal, expose → ochmoq, namoyish qilmoq
📘 pay → compensate, give, settle → to‘lamoq, berish
📘 put → place, set, lay → qo‘yish, joylashtirmoq
📘 read → peruse, study, examine → o‘qimoq, nazar solmoq
📘 run → jog, sprint, dash → yugurmoq, qochmoq"""
]

# ---------- MENU TUGMALARI ----------
menu_buttons = [
    ["1) Bot haqida ma'lumot ℹ️"],
    ["2) Adminga savol yozish ✉️"],
    ["3) IELTS ko‘p ishlatiladigan so‘zlar 📚"],
    ["4) Python kodlari va bepul darslar 🐍"],
    ["5) Matematik masalalar 🧮"],
    ["6) Dasturlash loyihalari 💻"],
    ["7) Qiziqarli faktlar 🌟"],
    ["8) Hayotiy maslahatlar 💡"],
    ["9) Botni baholash ⭐️"],
    ["10) Marvel kinolar 🎬"],
    ["11) Bot haqida to‘liq ma’lumot 📝"]
]

reply_markup = ReplyKeyboardMarkup(menu_buttons, resize_keyboard=True, one_time_keyboard=False)

# ---------- START FUNKSIYA ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men Bekzod Help Botman. 😄\n\n"
        "⚠️ Eslatma: Bu botda odob va etiborli so‘zlar ishlatish talab qilinadi. "
        "Betarbiya so‘zlar yoki haqorat taqiqlanadi. ⚠️\n\n"
        "Quyidagi bo‘limlardan birini tanlang:",
        reply_markup=reply_markup
    )

# ---------- MENYU TANLASH FUNKSIYASI ----------
async def menu_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    user = update.message.from_user

    if "Bot haqida ma'lumot" in text:
        await update.message.reply_text("Ushbu bot Bekzod Baratov tomonidan yaratilgan va Python tilida yozilgan ℹ️\n\n Siz biz bilan qoling sababi biz bu botga yangi funksiyalar qo'shib boramiz va qanday funksiyalar qushishni sizni fikringizga qarab tanlaymiz😉 ")

    elif "Adminga savol yozish" in text:
        await update.message.reply_text("Savolingizni yozing. Bot uni adminingizga yuboradi va tez orada javob olasiz. ✉️")
        questions[user.id] = None

    elif "IELTS ko‘p ishlatiladigan so‘zlar" in text:
        for block in ielts_blocks:
            await update.message.reply_text(block)

    elif "Python kodlari" in text:
        await update.message.reply_text("Python tutorials & examples: https://www.w3schools.com/python/ 🐍")

    elif "Matematik masalalar" in text:
        await update.message.reply_text("Math problems & solutions: https://www.khanacademy.org/math 🧮")

    elif "Dasturlash loyihalari" in text:
        await update.message.reply_text("Project ideas & tutorials: https://www.freecodecamp.org/news/100-projects/ 💻")

    elif "Qiziqarli faktlar" in text:
        await update.message.reply_text("Interesting facts: https://www.factslides.com/ 🌟")

    elif "Hayotiy maslahatlar" in text:
        await update.message.reply_text("Life advice & motivation: https://www.lifehack.org/ 💡")

    elif "Botni baholash" in text:
        await update.message.reply_text("Iltimos, botni 1 dan 10 gacha baholang (faqat raqam yozing). ⭐️")

    elif "Marvel kinolar" in text:
        await update.message.reply_text("Marvel movies list & info: https://www.marvel.com/movies 🎬")

    elif "Bot haqida to‘liq" in text:
        await update.message.reply_text("Bot nomi: Bekzod Help Bot, Muallif: Bekzod Baratov, Chiqgan sana: 2025-yil 5-noyabr\n\n Ushbu bot foydalanuvchilarga yordam berish, savol yuborish, bilim almashish va foydali resurslarga tezkor kirish imkonini yaratish uchun tuzilgan.\n Bizdan foydalanganingiz uchun men shaxsan uzim sizdan minnatdorman 😊\n")
    elif text.isdigit() and 1 <= int(text) <= 10:
     rating = int(text)
    ratings[user.id] = rating

    # Ballga qarab turli reaksiyalar
    if rating == 1:
        await update.message.reply_text("Voyy… nega shunchalik past? 😢")
    elif rating == 2:
        await update.message.reply_text("Hmm… yaxshilash kerak 😟")
    elif rating == 3:
        await update.message.reply_text("Voyy… nega kam? 😅")
    elif rating == 4:
        await update.message.reply_text("Rahmat! Lekin yaxshilash mumkin 😌")
    elif rating == 5:
        await update.message.reply_text("Rahmat sizga! 😄")
    elif rating == 6:
        await update.message.reply_text("Zo‘r, xursandman! 😃")
    elif rating == 7:
        await update.message.reply_text("Vauv, juda xursandman! 😎")
    elif rating == 8:
        await update.message.reply_text("Juda yaxshi! 👍")
    elif rating == 9:
        await update.message.reply_text("Ajoyib! Sizga minnatdorman! 🥳")
    elif rating == 10:
        await update.message.reply_text("Zo‘r! Sizga juda minnatdorman! 😊\nSticker: ⭐️")

    else:
        questions[user.id] = text
        await update.message.reply_text("Savolingiz qabul qilindi! Tez orada javobini kuting 😄")
        await context.bot.send_message(chat_id=ADMIN_ID,
            text=f"Yangi savol:\n{user.first_name} (@{user.username})\nSavol: {text}\n\nAdmin javob berish uchun yozing:\n/reply {user.id} Javob matni")

# ---------- ADMIN JAVOB FUNKSIYASI ----------
async def reply_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return

    args = context.args
    if len(args) < 2:
        await update.message.reply_text("Iltimos, format: /reply user_id Javob matni")
        return

    user_id = int(args[0])
    answer = " ".join(args[1:])
    try:
        await context.bot.send_message(chat_id=user_id, text=f"Admin javobi: {answer}")
        await update.message.reply_text("Javob foydalanuvchiga yuborildi!")
    except:
        await update.message.reply_text("Xato: foydalanuvchiga javob yuborib bo‘lmadi.")

# ---------- BOTNI ISHGA TUSHIRISH ----------
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), menu_choice))
app.add_handler(CommandHandler("reply", reply_command))
app.run_polling()
