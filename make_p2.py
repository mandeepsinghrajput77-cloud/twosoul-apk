h2 = """<body>
<div class="container">
  <header>
    <h1>2 Soul 💞</h1>
    <span class="badge">24h Auto-Wipe • ₹0</span>
  </header>

  <div id="feed-view">
    <p style="color:#94a3b8; font-size:0.85rem; margin-top:10px;">🔥 Tap any live link below to join & chat (Auto-deletes in 24h)</p>
    <div id="public-rooms-list">
      <div class="card" style="text-align:center; color:#94a3b8;">Scanning live public links...</div>
    </div>
  </div>

  <div id="create-view" class="hidden">
    <div class="card">
      <h3>✨ Generate a 24-Hour Link</h3>
      <input type="text" id="room-title" placeholder="Room Title (e.g. Movie Night / Study)" />
      <select id="room-privacy">
        <option value="true">🌍 Public Link (Show on Home Feed)</option>
        <option value="false">🔒 Private Couple/Group Link</option>
      </select>
      <select id="media-type" onchange="toggleInput()">
        <option value="youtube">▶️ YouTube Video / Shorts Link</option>
        <option value="url_video">🎬 Direct MP4 Video Link</option>
        <option value="local_video">📱 Phone Gallery Movie (Zero Upload)</option>
        <option value="book">📖 Book / PDF Link</option>
        <option value="image">🖼️ Image / Post Link</option>
      </select>
      <input type="text" id="media-url" placeholder="Paste YouTube, MP4, PDF, or Image URL..." />
      <input type="file" id="local-file" accept="video/*" class="hidden" />
      <button onclick="createRoom()">🚀 Generate & Open Room</button>
    </div>
  </div>

  <div id="room-view" class="hidden">
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h3 id="active-title">Room</h3>
        <span id="online-badge" style="color:#34d399; font-size:0.85rem; font-weight:bold;">👥 1 Online • 24h</span>
      </div>
      <div style="display:flex; gap:8px; margin-top:8px;">
        <button class="secondary" onclick="copyLink()">🔗 Copy Invite Link</button>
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
    </div>
  </div>
</div>

<div class="bottom-nav" id="bottom-nav">
  <button class="secondary" onclick="switchTab('feed')">🌍 Public Links</button>
  <button onclick="switchTab('create')">➕ Generate Link</button>
</div>
"""
open("index.html", "a").write(h2)
print("Part 2 Done!")
