with open("index.html", "r", encoding="utf-8") as f:
    code = f.read()

# पहले से कोई अधूरा बटन हो तो साफ करें
import re
code = re.sub(r'<div style="display:flex;gap:8px;margin-top:8px;">\s*<button[^>]*onclick="shareWhatsApp\(\)".*?</div>\s*', '', code, flags=re.DOTALL)

# अब पक्का HTML बटन जोड़ें
social_html = """<div style="display:flex;gap:8px;margin-top:8px;">
    <button style="flex:1;padding:10px;border:none;border-radius:8px;background:#22c55e;color:#fff;font-weight:bold;font-size:0.9rem;cursor:pointer;" onclick="shareWhatsApp()">💬 WhatsApp</button>
    <button style="flex:1;padding:10px;border:none;border-radius:8px;background:linear-gradient(45deg,#f09433,#e6683c,#dc2743,#cc2366,#bc1888);color:#fff;font-weight:bold;font-size:0.9rem;cursor:pointer;" onclick="shareInstagram()">📸 Instagram</button>
</div>
<div id="media-box"></div>"""

assert '<div id="media-box"></div>' in code, "media-box nahi mila!"
code = code.replace('<div id="media-box"></div>', social_html, 1)

# फंक्शन अगर नहीं हैं तो जोड़ें
if "function shareWhatsApp()" not in code:
    social_js = """function shareWhatsApp() {
    const link = (typeof LIVE_HOST !== 'undefined' && typeof shareQuery !== 'undefined') ? (LIVE_HOST + shareQuery) : window.location.href;
    const msg = encodeURIComponent("💖 Join my 2 Soul Private Live Room (Auto-deletes in 24h): " + link);
    window.open("https://whatsapp.com" + msg, "_blank");
}

async function shareInstagram() {
    const link = (typeof LIVE_HOST !== 'undefined' && typeof shareQuery !== 'undefined') ? (LIVE_HOST + shareQuery) : window.location.href;
    const text = "💖 Join my 2 Soul Private Live Room (24h Auto-Wipe): " + link;
    if (navigator.share) {
        try {
            await navigator.share({ title: '2 Soul Live Room', text: text, url: link });
            return;
        } catch (e) {}
    }
    navigator.clipboard.writeText(text);
    alert("📋 Link Copied! Opening Instagram — paste in DM or Story.");
    window.open("https://instagram.com", "_blank");
}

function copyLink()"""
    code = code.replace("function copyLink()", social_js, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(code)

print("✅ 100% FIXED: Buttons Added!")
