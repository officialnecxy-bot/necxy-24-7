import random
import requests
import time
import threading
from flask import Flask

# [IDENTITY]
BOT_TOKEN = '8670142278:AAFaRE801HWoYdknhvdgi2aFXDsIdn0M-vU'
OWNER_ID = '930866423'
OWNER_USER = 'i_necxy'
OWNER_NAME = '𝗡 𝗘 𝗖 𝗫 𝗬'

app = Flask(__name__)

@app.route('/')
def home():
    return "NECXY 24/7 SYSTEM ONLINE"

def start_hunt():
    prefixes = ['484718', '414720', '511669', '484734', '414740', '414794', '400971', '431307', '511657']
    while True:
        target = random.choice(prefixes)[:4] + str(random.randint(10, 99))
        try:
            r = requests.get(f"https://lookup.binlist.net/{target}", timeout=5).json()
            if r.get('type', '').upper() == "PREPAID":
                # [PREMIUM CLEAN FORMAT]
                text = f"🔥 <b><u>𝗡𝗘𝗖𝗫𝗬 𝗘𝗟𝗜𝗧𝗘 𝗛𝗜𝗧</u></b> 🔥\n\n💎 <b>𝐁𝐈𝐍:</b> <code>{target}</code>\n👤 <b>𝐎𝐰𝐧𝐞𝐫:</b> <a href='https://t.me/{OWNER_USER}'>{OWNER_NAME}</a>\n━━━━━━━━━━━━━━━━━━\n🏛 <b>𝐁𝐚𝐧𝐤:</b> <code>{r.get('bank', {}).get('name', 'PRIVATE ISSUER')}</code>\n📊 <b>𝐋𝐞𝐯𝐞𝐥:</b> <code>{r.get('level', 'NON-VBV')}</code>\n🌍 <b>𝐂𝐨𝐮𝐧𝐭𝐫𝐲:</b> <code>{r.get('country', {}).get('name', 'UNKNOWN')}</code>\n━━━━━━━━━━━━━━━━━━\n🛰 <b>𝐒𝐭𝐚𝐭𝐮𝐬:</b> 🟢 𝗪𝗢𝗥𝗞𝗜𝗡𝗚 𝗚𝗘𝗡 (𝟮𝟰/𝟳)"
                requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", 
                             json={"chat_id": OWNER_ID, "text": text, "parse_mode": "HTML", "disable_web_page_preview": True})
            time.sleep(2)
        except:
            time.sleep(5)

if __name__ == "__main__":
    threading.Thread(target=start_hunt).start()
    app.run(host='0.0.0.0', port=10000)
