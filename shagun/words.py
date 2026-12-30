"""What the family hears. Plain words, three languages."""
T = {
"en": {"ask": "Did you open it?", "yes": "Yes, I opened it", "no": "No", "if_no": "Good. Delete it now. I will keep watching.", "tomorrow": "I will ask you again tomorrow.", "steps": ["Turn off mobile data and Wi-Fi on that phone now.", "From another phone, call your bank and ask them to block your account and cards.", "Call 1930, the cyber crime helpline. Sooner is better.", "Remove the app. If the phone will not let you, take it to someone you trust.", "Change your bank and email passwords from another phone.", "Tell your contacts not to open anything sent from your number."], "yes_title": "Do these now, in this order", "checkin": "I am checking on you", "checkin_why": "You told me you had opened this file.", "checkin_do": "Did you call the bank and 1930? If any money is missing, call 1930 again right now.", "remind": "Did you open this file?", "remind_why": "I warned you about it and have not heard back.", "remind_do": "Answer on the family page, or ask someone at home to help you.",
 "maker": "It was made by the same people as a file I already know is dangerous.", "why_new": "", "why_maker": "I know this maker. They already tried to trick someone in your family.", "why_changed": "I was not sure about this file before. Now I am: the same people sent a dangerous one.",
 "danger": "Do not open this", "caution": "Wait. Ask your family first", "calm": "This looks like an ordinary file",
 "apk": "This is an app, not a wedding card. A real card comes as a picture, a video or a PDF.", "zip": "This is a bundle of files, not a card.",
 "picture": "It is a real picture. Looking at it is fine.", "video": "It is a real video. Watching it is fine.", "pdf": "It is a PDF document.", "unknown": "I cannot tell what this file is.",
 "sms": "It can read your messages, including bank OTPs.", "notif": "It can read every notification, including bank alerts.", "access": "It can see your screen and press buttons for you.",
 "admin": "It can take control of the phone and block you from removing it.", "sendsms": "It can send messages from your number.", "install": "It can put more apps on your phone.",
 "overlay": "It can put fake screens on top of your bank app.", "contacts": "It can copy your contacts and trick them next.", "calls": "It can make calls or read your call list.",
 "telegram": "It has a hidden address for sending your data to a stranger.", "hidden": "Its contents are hidden or broken. Honest apps do not do this.", "pdfcode": "It contains hidden actions.", "link": "It has links inside. Do not pay or log in from them.",
 "do_danger": "Delete it. Call the person who sent it: their phone may be hacked. If you already opened it, turn off mobile data and call 1930.",
 "do_caution": "Do not open it yet. Call the sender and ask what it is.", "do_calm": "Even so, never pay money or share an OTP because a card asks you to.",
 "seen": "This same file has been checked {n} times before."},
"ta": {"ask": "இதை ஏற்கனவே திறந்துட்டீங்களா?", "yes": "ஆமா, திறந்துட்டேன்", "no": "இல்ல", "if_no": "நல்லது. இப்பவே அழிச்சிடுங்க. நான் தொடர்ந்து பார்த்துக்கிறேன்.", "tomorrow": "நாளைக்கு மறுபடி கேட்கிறேன்.", "steps": ["அந்த போன்ல mobile data-வையும் Wi-Fi-யையும் இப்பவே அணைங்க.", "வேற போன்ல இருந்து பேங்குக்கு அழைச்சு, account-ஐயும் card-ஐயும் முடக்கச் சொல்லுங்க.", "1930-க்கு அழைங்க. இது சைபர் குற்ற உதவி எண். சீக்கிரம் அழைச்சா நல்லது.", "அந்த app-ஐ நீக்குங்க. நீக்க விடலைன்னா நம்பிக்கையான ஒருத்தர்கிட்ட போனைக் கொடுங்க.", "வேற போன்ல இருந்து பேங்க், email password-களை மாத்துங்க.", "உங்க நம்பர்ல இருந்து வர்ற எதையும் திறக்க வேண்டாம்னு தெரிஞ்சவங்ககிட்ட சொல்லுங்க."], "yes_title": "இதை இப்பவே, இதே வரிசையில செய்யுங்க", "checkin": "எப்படி இருக்கீங்கன்னு கேட்க வந்தேன்", "checkin_why": "இந்த file-ஐ திறந்துட்டதா சொன்னீங்க.", "checkin_do": "பேங்குக்கும் 1930-க்கும் அழைச்சீங்களா? பணம் போயிருந்தா இப்பவே மறுபடி 1930-க்கு அழைங்க.", "remind": "இந்த file-ஐ திறந்தீங்களா?", "remind_why": "இதைப் பத்தி எச்சரிச்சேன், இன்னும் பதில் வரல.", "remind_do": "குடும்பப் பக்கத்துல பதில் சொல்லுங்க, இல்லைன்னா வீட்ல ஒருத்தர்கிட்ட உதவி கேளுங்க.",
 "maker": "ஆபத்துன்னு எனக்குத் தெரிஞ்ச file-ஐ உருவாக்கினவங்களே இதையும் உருவாக்கியிருக்காங்க.", "why_new": "", "why_maker": "இதை உருவாக்கினவங்களை எனக்குத் தெரியும். உங்க குடும்பத்துல ஒருத்தரை ஏற்கனவே ஏமாத்தப் பார்த்தாங்க.", "why_changed": "இந்த file பத்தி முன்னாடி எனக்கு சந்தேகம் இருந்தது. இப்போ உறுதியாத் தெரியும்: அதே ஆளுங்க இன்னொரு ஆபத்தான file அனுப்பியிருக்காங்க.",
 "danger": "இதைத் திறக்காதீங்க", "caution": "பொறுங்க. வீட்ல கேட்டுட்டு திறங்க", "calm": "இது சாதாரண file மாதிரி இருக்கு",
 "apk": "இது கல்யாணப் பத்திரிகை இல்ல, ஒரு app. உண்மையான பத்திரிகை படமா, வீடியோவா, PDF-ஆ தான் வரும்.", "zip": "இது பத்திரிகை இல்ல, பல file சேர்ந்த கட்டு.",
 "picture": "இது உண்மையான படம். பார்க்கலாம்.", "video": "இது உண்மையான வீடியோ. பார்க்கலாம்.", "pdf": "இது ஒரு PDF.", "unknown": "இது என்ன file-னு எனக்குத் தெரியல.",
 "sms": "உங்க மெசேஜ் எல்லாத்தையும், பேங்க் OTP-யையும் படிக்கும்.", "notif": "பேங்க் அலர்ட் உட்பட எல்லா அறிவிப்பையும் படிக்கும்.", "access": "உங்க திரையைப் பார்த்து, உங்களுக்குப் பதிலா பட்டனை அழுத்தும்.",
 "admin": "போனை முழுசா பிடிச்சுக்கும், நீக்க விடாது.", "sendsms": "உங்க நம்பர்ல இருந்து மெசேஜ் அனுப்பும்.", "install": "உங்க போன்ல வேற app-களைப் போடும்.",
 "overlay": "பேங்க் app மேல போலித் திரையைக் காட்டும்.", "contacts": "உங்க தொடர்புகளை எடுத்து அடுத்து அவங்களை ஏமாத்தும்.", "calls": "உங்க போன்ல இருந்து அழைக்கும், அழைப்புப் பட்டியலைப் படிக்கும்.",
 "telegram": "உங்க தகவலை அந்நியருக்கு அனுப்ப மறைமுக முகவரி இருக்கு.", "hidden": "உள்ள இருக்கிறதை மறைச்சிருக்காங்க. நல்ல app இப்படிச் செய்யாது.", "pdfcode": "இதுக்குள்ள மறைமுகச் செயல்கள் இருக்கு.", "link": "உள்ள link இருக்கு. அதுல பணம் கட்டாதீங்க, login பண்ணாதீங்க.",
 "do_danger": "அழிச்சிடுங்க. அனுப்பினவருக்கு போன் பண்ணுங்க, அவங்க போன் hack ஆகியிருக்கலாம். ஏற்கனவே திறந்திருந்தா mobile data-வை அணைச்சு 1930-க்கு அழைங்க.",
 "do_caution": "இப்போ திறக்காதீங்க. அனுப்பினவருக்கு போன் பண்ணி கேளுங்க.", "do_calm": "இருந்தாலும் பத்திரிகை கேட்டதுன்னு பணமோ OTP-யோ கொடுக்காதீங்க.",
 "seen": "இதே file-ஐ முன்னாடி {n} தடவை பார்த்திருக்கேன்."},
"hi": {"ask": "क्या आपने इसे खोल लिया था?", "yes": "हाँ, खोल लिया", "no": "नहीं", "if_no": "अच्छा है। इसे अभी हटा दीजिए। मैं नज़र रखूँगा।", "tomorrow": "मैं कल फिर पूछूँगा।", "steps": ["उस फ़ोन का मोबाइल डेटा और वाई-फ़ाई अभी बंद कीजिए।", "दूसरे फ़ोन से बैंक को कॉल करके खाता और कार्ड ब्लॉक करवाइए।", "1930 पर कॉल कीजिए, यह साइबर अपराध हेल्पलाइन है। जितनी जल्दी, उतना अच्छा।", "वह ऐप हटाइए। फ़ोन न हटाने दे तो किसी भरोसेमंद व्यक्ति को दिखाइए।", "दूसरे फ़ोन से बैंक और ईमेल के पासवर्ड बदलिए।", "अपने संपर्कों को बताइए कि आपके नंबर से आई कोई चीज़ न खोलें।"], "yes_title": "ये काम अभी, इसी क्रम में कीजिए", "checkin": "मैं आपका हाल पूछने आया हूँ", "checkin_why": "आपने बताया था कि यह फ़ाइल खोल ली थी।", "checkin_do": "क्या आपने बैंक और 1930 को कॉल किया? पैसे कटे हों तो अभी फिर 1930 पर कॉल कीजिए।", "remind": "क्या आपने यह फ़ाइल खोली थी?", "remind_why": "मैंने इसके बारे में चेताया था, अभी तक जवाब नहीं मिला।", "remind_do": "परिवार वाले पन्ने पर जवाब दीजिए, या घर में किसी से मदद लीजिए।",
 "maker": "इसे उन्हीं लोगों ने बनाया है जिनकी एक ख़तरनाक फ़ाइल मैं पहले पकड़ चुका हूँ।", "why_new": "", "why_maker": "मैं इसे बनाने वालों को जानता हूँ। वे आपके परिवार में किसी को पहले ही ठगने की कोशिश कर चुके हैं।", "why_changed": "इस फ़ाइल पर मुझे पहले शक था। अब पक्का है: उन्हीं लोगों ने एक और ख़तरनाक फ़ाइल भेजी है।",
 "danger": "इसे मत खोलिए", "caution": "रुकिए, पहले घर में पूछिए", "calm": "यह साधारण फ़ाइल लगती है",
 "apk": "यह शादी का कार्ड नहीं, एक ऐप है। असली कार्ड फ़ोटो, वीडियो या PDF में आता है।", "zip": "यह कार्ड नहीं, कई फ़ाइलों का बंडल है।",
 "picture": "यह असली फ़ोटो है। देख सकते हैं।", "video": "यह असली वीडियो है। देख सकते हैं।", "pdf": "यह एक PDF है।", "unknown": "यह कैसी फ़ाइल है, मैं नहीं बता सकता।",
 "sms": "यह आपके मैसेज और बैंक का OTP पढ़ सकता है।", "notif": "यह बैंक अलर्ट समेत हर सूचना पढ़ सकता है।", "access": "यह आपकी स्क्रीन देखकर खुद बटन दबा सकता है।",
 "admin": "यह फ़ोन पर कब्ज़ा कर सकता है और हटाने नहीं देगा।", "sendsms": "यह आपके नंबर से मैसेज भेज सकता है।", "install": "यह फ़ोन में और ऐप डाल सकता है।",
 "overlay": "यह बैंक ऐप के ऊपर नकली स्क्रीन दिखा सकता है।", "contacts": "यह आपके संपर्क चुराकर उन्हें ठग सकता है।", "calls": "यह कॉल कर सकता है या कॉल सूची पढ़ सकता है।",
 "telegram": "इसमें आपका डेटा अजनबी को भेजने का छिपा पता है।", "hidden": "इसके अंदर की चीज़ें छिपाई गई हैं। अच्छे ऐप ऐसा नहीं करते।", "pdfcode": "इसमें छिपी हुई क्रियाएँ हैं।", "link": "इसमें लिंक हैं। उनसे पैसे न भेजें, लॉगिन न करें।",
 "do_danger": "इसे हटा दीजिए। भेजने वाले को फ़ोन कीजिए, उनका फ़ोन हैक हो सकता है। अगर खोल चुके हैं तो मोबाइल डेटा बंद करके 1930 पर कॉल कीजिए।",
 "do_caution": "अभी मत खोलिए। भेजने वाले से फ़ोन पर पूछिए।", "do_calm": "फिर भी कार्ड के कहने पर पैसे या OTP कभी मत दीजिए।",
 "seen": "यही फ़ाइल पहले {n} बार जाँची गई है।"}}

def speak(r, lang, seen=0, why="new"):
    t = T.get(lang, T["en"])
    out = {"title": t[r["verdict"]], "why": t["why_" + why], "what": t[r["kind"]], "signs": [t[s] for s in r["signs"]], "do": t["do_" + r["verdict"]],
           "seen": t["seen"].format(n=seen) if seen else ""}
    if r["verdict"] == "danger": out["ask"] = {k: t[k] for k in ("ask", "yes", "no", "if_no", "yes_title", "steps", "tomorrow")}
    return out

def follow(lang, kind):
    """What the agent says later: opened (steps to recover), checkin (a day after a yes), remind (no answer yet)."""
    t = T[lang]
    if kind == "opened": return {"title": t["yes_title"], "why": t["checkin_why"], "what": "", "signs": t["steps"], "do": t["tomorrow"]}
    return {"title": t[kind], "why": t[kind + "_why"], "what": "", "signs": [], "do": t[kind + "_do"]}
