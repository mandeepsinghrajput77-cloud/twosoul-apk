p1 = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="manifest" href="/manifest.json" />
  <meta name="theme-color" content="#38bdf8" />
  <title>2 Soul - 24h Live Connection</title>
  <style>
    * { box-sizing: border-box; font-family: system-ui, sans-serif; margin: 0; padding: 0; }
    body { background: #0f172a; color: #f8fafc; padding: 14px; }
    .container { max-width: 600px; margin: auto; }
    header { display: flex; justify-content: space-between; align-items: center; padding-bottom: 12px; border-bottom: 1px solid #1e293b; }
    h1 { font-size: 1.5rem; color: #38bdf8; }
    .badge { background: #ef4444; font-size: 0.75rem; padding: 3px 8px; border-radius: 12px; font-weight: bold; }
    .card { background: #1e293b; padding: 14px; border-radius: 12px; margin-top: 14px; }
    input, select, button { width: 100%; padding: 10px; margin-top: 8px; border-radius: 8px; border: none; font-size: 0.95rem; }
    input, select { background: #0f172a; color: white; border: 1px solid #334155; }
    button { background: #38bdf8; color: #0f172a; font-weight: bold; cursor: pointer; }
    button.danger { background: #ef4444; color: white; }
    button.secondary { background: #334155; color: white; }
    .room-item { display: flex; justify-content: space-between; align-items: center; background: #0f172a; padding: 12px; border-radius: 8px; margin-top: 10px; border: 1px solid #334155; }
    .hidden { display: none; }
    .video-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 10px; }
    video.cam { width: 100%; height: 120px; background: #000; border-radius: 8px; object-fit: cover; }
    #media-box { width: 100%; margin-top: 10px; border-radius: 8px; overflow: hidden; background: #000; }
    .emoji-bar { display: flex; justify-content: space-around; margin-top: 8px; }
    .emoji-btn { width: auto; padding: 6px 12px; font-size: 1.2rem; background: #0f172a; border: 1px solid #334155; border-radius: 20px; }
    .fly-emoji { position: fixed; bottom: 80px; font-size: 2rem; pointer-events: none; animation: flyUp 2.2s ease-out forwards; z-index: 999; }
    @keyframes flyUp { 0% { transform: translateY(0) scale(0.8); opacity: 1; } 100% { transform: translateY(-350px) scale(1.4); opacity: 0; } }
    #chat-box { height: 160px; overflow-y: auto; background: #0f172a; padding: 10px; border-radius: 8px; margin-top: 10px; font-size: 0.9rem; }
    .msg { margin-bottom: 6px; }
    .msg span { color: #38bdf8; font-weight: bold; }
  </style>
</head>
<body>
<div class="container">
  <header>
    <h1>2 Soul 💞</h1>
    <span class="badge">24h Auto-Wipe • ₹0</span>
  </header>
  <div id="lobby-view">
    <div class="card">
      <h3>Create a 24-Hour Room</h3>
      <input type="text" id="room-title" placeholder="Room Title (e.g. Movie Night / Study)" />
      <select id="room-privacy">
        <option value="true">🌍 Public Room (Show on Home Page)</option>
        <option value="false">🔒 Private Couple/Group Link</option>
      </select>
      <select id="media-type" onchange="toggleInput()">
        <option value="youtube">▶️ YouTube Video / Shorts Link</option>
        <option value="social">📱 Instagram Reel / Facebook Video / Image</option>
        <option value="url_video">🎬 Direct MP4 Video Link</option>
        <option value="local_video">📱 Phone Gallery Movie (Zero Upload)</option>
        <option value="book">📖 Book / PDF Link</option>
      </select>
      <input type="text" id="media-url" placeholder="Paste YouTube, Insta, FB, PDF, or Image URL..." />
      <input type="file" id="local-file" accept="video/*" class="hidden" />
      <button onclick="createRoom()">Create & Start Live Room</button>
    </div>
    <div class="card">
      <h3>🔥 Live Public Rooms (Make Friends)</h3>
      <div id="public-rooms-list"><p style="color:#94a3b8; margin-top:8px;">Scanning live rooms...</p></div>
    </div>
  </div>
  <div id="room-view" class="hidden">
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h3 id="active-title">Room</h3>
        <span id="online-badge" style="color:#34d399; font-size:0.85rem; font-weight:bold;">👥 1 Online • 24h</span>
      </div>
      <div style="display:flex; gap:8px; margin-top:8px;">
        <button class="secondary" onclick="copyLink()">🔗 Copy Link</button>
        <button class="danger" onclick="burnRoom()">🔥 Burn Now</button>
      </div>
      <div id="media-box"></div>
      <div class="video-grid">
        <video id="local-cam" class="cam" autoplay muted playsinline></video>
        <video id="remote-cam" class="cam" autoplay playsinline></video>
      </div>
      <button class="secondary" onclick="startCamera()">📹 Turn On Camera & Mic</button>
      <div class="emoji-bar">
        <button class="emoji-btn" onclick="sendEmoji('❤️')">❤️</button>
        <button class="emoji-btn" onclick="sendEmoji('😂')">😂</button>
        <button class="emoji-btn" onclick="sendEmoji('🔥')">🔥</button>
        <button class="emoji-btn" onclick="sendEmoji('😭')">😭</button>
        <button class="emoji-btn" onclick="sendEmoji('🎉')">🎉</button>
      </div>
      <div id="chat-box"></div>
      <div style="display:flex; gap:6px; margin-top:8px;">
        <input type="text" id="chat-input" placeholder="Say something (no history)..." style="margin-top:0;" />
        <button onclick="sendChat()" style="width:90px; margin-top:0;">Send</button>
      </div>
      <button class="secondary" onclick="leaveRoom()" style="margin-top:10px;">⬅ Back to Home</button>
    </div>
  </div>
</div>
"""
open("index.html", "w").write(p1)
print("HTML Part 1 Saved!")
