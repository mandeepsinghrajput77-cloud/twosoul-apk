with open("index.html", "r", encoding="utf-8") as f:
    code = f.read()

target = '<button class="danger" onclick="burnRoom()">🔥 Burn Now</button>\n</div>'
wa_btn = target + '\n<button style="width:100%;margin-top:8px;padding:10px;border:none;border-radius:8px;background:#22c55e;color:#fff;font-weight:bold;font-size:0.95rem;cursor:pointer;" onclick="shareWhatsApp()">💬 Share on WhatsApp</button>'

if "shareWhatsApp()" not in code:
    code = code.replace(target, wa_btn, 1)

wa_func = """function shareWhatsApp() {
    const link = (typeof LIVE_HOST !== 'undefined' && typeof shareQuery !== 'undefined') ? (LIVE_HOST + shareQuery) : window.location.href;
    const msg = encodeURIComponent("💖 Join my 2 Soul Private Live Room (Auto-deletes in 24h): " + link);
    window.open("https://whatsapp.com" + msg, "_blank");
}
function copyLink()"""

if "function shareWhatsApp()" not in code:
    code = code.replace("function copyLink()", wa_func, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(code)

print("✅ WhatsApp Share Button Added!")
