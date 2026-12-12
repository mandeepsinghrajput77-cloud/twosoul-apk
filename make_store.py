priv = """<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Privacy Policy - 2 Soul</title><style>body{font-family:sans-serif;background:#0f172a;color:#f8fafc;padding:20px;line-height:1.6;max-width:650px;margin:auto}h1,h2{color:#38bdf8}</style></head><body><h1>Privacy Policy for 2 Soul</h1><p>Last updated: December 2026</p><h2>1. Zero Data Retention (24-Hour Auto-Wipe)</h2><p>2 Soul is designed with strict privacy. All rooms, shared links, and live messages automatically expire within 24 hours. Chat messages and live video streams are transmitted peer-to-peer and are never permanently stored on our servers.</p><h2>2. Camera & Microphone</h2><p>Camera and microphone access is used strictly during active live sessions when manually enabled by the user.</p><h2>3. Safety & Reporting</h2><p>Users can report or exit any public room immediately using the in-app Report button.</p></body></html>"""
open("privacy.html", "w").write(priv)
open("www/privacy.html", "w").write(priv)

s = open("index.html").read()

# 1. Add Mini Browser & Report buttons in Room View
old_btn = '<button class="secondary" onclick="startCamera()">📹 Turn On Camera & Mic</button>'
new_btn = '<button class="secondary" onclick="startCamera()">📹 Turn On Camera & Mic</button>\n      <div style="display:flex;gap:8px;margin-top:8px;"><button onclick="shareMiniBrowser()" style="margin-top:0;">🌐 Share Link (Mini Browser)</button><button class="danger" onclick="reportRoom()" style="width:auto;padding:10px 14px;margin-top:0;">🚨 Report</button></div>'
s = s.replace(old_btn, new_btn)

# 2. Add P2P Link Share & Mini Browser Opener JS
old_d = "else if (d.type === 'emoji') { spawnEmoji(d.e); dataConns.forEach(x => { if (x !== c && x.open) x.send(d); }); }"
new_d = old_d + "\n      else if (d.type === 'link') { openInMiniBrowser(d.url, true); dataConns.forEach(x => { if (x !== c && x.open) x.send(d); }); }"
s = s.replace(old_d, new_d)

mb_js = """function shareMiniBrowser() {
    const u = prompt("Paste Instagram, Facebook, or any Website link to open together:");
    if (!u || !u.trim()) return;
    const cleanU = u.trim().startsWith("http") ? u.trim() : "https://" + u.trim();
    dataConns.forEach(c => { if (c.open) c.send({ type: 'link', url: cleanU }); });
    openInMiniBrowser(cleanU, false);
  }
  async function openInMiniBrowser(url, fromPartner) {
    if (fromPartner && !confirm("Partner shared a link:\\n" + url + "\\n\\nOpen in Mini Browser?")) return;
    if (window.Capacitor && window.Capacitor.Plugins && window.Capacitor.Plugins.Browser) {
      await window.Capacitor.Plugins.Browser.open({ url });
    } else {
      window.open(url, "_blank");
    }
  }
  function reportRoom() {
    if (confirm("Report this room for inappropriate content and leave immediately?")) {
      roomsRef.get(currentRoomId).put({ burned: true });
      alert("Room reported and blocked. Thank you for keeping 2 Soul safe.");
      leaveRoom();
    }
  }
  function sendEmoji(e) {"""

s = s.replace("function sendEmoji(e) {", mb_js)
open("index.html", "w").write(s)
open("www/index.html", "w").write(s)
print("STEP 1 STORE FEATURES READY!")
