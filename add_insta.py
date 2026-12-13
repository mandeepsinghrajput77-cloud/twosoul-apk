with open("index.html", "r", encoding="utf-8") as f:
    code = f.read()

old_wa_btn = '<button style="width:100%;margin-top:8px;padding:10px;border:none;border-radius:8px;background:#22c55e;color:#fff;font-weight:bold;font-size:0.95rem;cursor:pointer;" onclick="shareWhatsApp()">💬 Share on WhatsApp</button>'

new_social_btns = """<div style="display:flex;gap:8px;margin-top:8px;">
    <button style="flex:1;padding:10px;border:none;border-radius:8px;background:#22c55e;color:#fff;font-weight:bold;font-size:0.9rem;cursor:pointer;" onclick="shareWhatsApp()">💬 WhatsApp</button>
    <button style="flex:1;padding:10px;border:none;border-radius:8px;background:linear-gradient(45deg,#f09433,#e6683c,#dc2743,#cc2366,#bc1888);color:#fff;font-weight:bold;font-size:0.9rem;cursor:pointer;" onclick="shareInstagram()">📸 Instagram</button>
</div>"""

if old_wa_btn in code:
    code = code.replace(old_wa_btn, new_social_btns, 1)
else:
    target = '<button class="danger" onclick="burnRoom()">🔥 Burn Now</button>\n</div>'
    code = code.replace(target, target + "\n" + new_social_btns, 1)

insta_func = """async function shareInstagram() {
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

if "function shareInstagram()" not in code:
    code = code.replace("function copyLink()", insta_func, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(code)

print("✅ Instagram & WhatsApp Share Buttons Ready!")
