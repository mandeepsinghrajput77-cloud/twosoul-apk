yt_e = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,121,111,117,116,117,98,101,46,99,111,109,47,101,109,98,101,100,47]))
fb_e = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,102,97,99,101,98,111,111,107,46,99,111,109,47,112,108,117,103,105,110,115,47,118,105,100,101,111,46,112,104,112,63,104,114,101,102,61]))
gv_e = "".join(map(chr, [104,116,116,112,115,58,47,47,100,111,99,115,46,103,111,111,103,108,101,46,99,111,109,47,103,118,105,101,119,63,117,114,108,61]))

p2b = f"""  function joinRoom(id, isHost = false) {{
    currentRoomId = id;
    window.history.pushState({{}}, '', '?room=' + id);
    document.getElementById('lobby-view').classList.add('hidden');
    document.getElementById('room-view').classList.remove('hidden');
    const roomNode = roomsRef.get(id);
    let ready = false;

    const myId = "u_" + Math.random().toString(36).substr(2, 6);
    setInterval(() => {{ if (currentRoomId) roomsRef.get(currentRoomId).get('users').get(myId).put(Date.now()); }}, 3000);
    roomNode.get('users').put({{ [myId]: Date.now() }});
    roomNode.get('users').on((u) => {{
      if (!u) return;
      const now = Date.now();
      const count = Object.keys(u).filter(k => k !== '_' && typeof u[k] === 'number' && (now - u[k] < 10000)).length;
      const badge = document.getElementById('online-badge');
      if (badge) badge.innerText = "👥 " + Math.max(1, count) + " Online • 24h";
    }});

    roomNode.on((room) => {{
      if (!room) return;
      if (room.burned || (Date.now() - room.createdAt > LIMIT_24H)) {{
        alert("Room expired (24h limit) or burned!");
        location.href = window.location.pathname;
        return;
      }}
      document.getElementById('active-title').innerText = room.title;
      if (!ready) {{ ready = true; renderMedia(room, roomNode, isHost); }}
      const vid = document.getElementById('sync-video');
      if (vid && room.mediaType === 'url_video') {{
        if (Math.abs(vid.currentTime - room.videoTime) > 2) vid.currentTime = room.videoTime;
        room.isPlaying ? vid.play().catch(()=>{{}}) : vid.pause();
      }}
    }});

    const seenE = {{}};
    roomNode.get('emojis').map().on((d, eId) => {{
      if (!d || seenE[eId] || (Date.now() - d.t > 5000)) return;
      seenE[eId] = true;
      spawnEmoji(d.e);
    }});

    const seen = {{}};
    roomNode.get('chat').map().on((msg, mId) => {{
      if (!msg || seen[mId] || (Date.now() - msg.time > LIMIT_24H)) return;
      seen[mId] = true;
      const box = document.getElementById('chat-box');
      box.innerHTML += '<div class="msg"><span>' + msg.user + ':</span> ' + msg.text + '</div>';
      box.scrollTop = box.scrollHeight;
    }});
  }}

  function renderMedia(room, roomNode, isHost) {{
    const box = document.getElementById('media-box');
    const u = room.mediaUrl.trim();
    if (room.mediaType === 'youtube') {{
      const m = u.match(/(?:v=|youtu\\.be\\/|embed\\/|shorts\\/)([\\w-]{{11}})/);
      const vidId = m ? m[1] : "dQw4w9WgXcQ";
      box.innerHTML = '<iframe width="100%" height="230" src="{yt_e}' + vidId + '?autoplay=1&playsinline=1" frameborder="0" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>';
    }} else if (room.mediaType === 'social') {{
      if (u.includes("instagram.com")) {{
        const cleanIg = u.split("?")[0].replace(/\\/$/, "") + "/embed";
        box.innerHTML = '<iframe src="' + cleanIg + '" width="100%" height="420" frameborder="0" scrolling="no" allowtransparency="true"></iframe>';
      }} else if (u.includes("facebook.com") || u.includes("fb.watch")) {{
        box.innerHTML = '<iframe src="{fb_e}' + encodeURIComponent(u) + '&show_text=false" width="100%" height="300" style="border:none;overflow:hidden" scrolling="no" frameborder="0" allowFullScreen="true"></iframe>';
      }} else {{
        box.innerHTML = '<img src="' + u + '" style="width:100%;max-height:300px;object-fit:contain;" />';
      }}
    }} else if (room.mediaType === 'url_video') {{
      box.innerHTML = '<video id="sync-video" width="100%" controls src="' + u + '"></video>';
      const vid = document.getElementById('sync-video');
      vid.onplay = () => roomNode.put({{ isPlaying: true, videoTime: vid.currentTime }});
      vid.onpause = () => roomNode.put({{ isPlaying: false, videoTime: vid.currentTime }});
    }} else if (room.mediaType === 'local_video') {{
      const file = document.getElementById('local-file').files[0];
      if (isHost && file) {{
        box.innerHTML = '<video id="local-movie" width="100%" controls src="' + URL.createObjectURL(file) + '"></video>';
        const vid = document.getElementById('local-movie');
        vid.onplay = () => {{
          localMovieStream = vid.captureStream ? vid.captureStream() : vid.mozCaptureStream();
          initStream(roomNode, localMovieStream);
        }};
      }} else {{
        box.innerHTML = '<video id="remote-movie" width="100%" controls autoplay playsinline></video><p style="padding:8px;font-size:0.85rem;color:#38bdf8;">Waiting for Host stream...</p>';
        initStream(roomNode, null);
      }}
    }} else if (room.mediaType === 'book') {{
      box.innerHTML = '<iframe src="{gv_e}' + encodeURIComponent(u) + '&embedded=true" style="width:100%;height:300px;border:none;"></iframe>';
    }}
  }}

  function initStream(roomNode, stream) {{
    peer = new Peer();
    peer.on('open', id => {{
      roomNode.get('moviePeer').put({{ id }});
      if (!stream) {{
        roomNode.get('moviePeer').on(d => {{
          if (d && d.id && d.id !== id) {{
            peer.call(d.id, new MediaStream()).on('stream', s => {{
              const rm = document.getElementById('remote-movie');
              if (rm) rm.srcObject = s;
            }});
          }}
        }});
      }}
    }});
    peer.on('call', call => call.answer(stream || new MediaStream()));
  }}

  function sendEmoji(e) {{ roomsRef.get(currentRoomId).get('emojis').set({{ e, t: Date.now() }}); }}
  function spawnEmoji(e) {{
    const el = document.createElement('div');
    el.className = 'fly-emoji';
    el.innerText = e;
    el.style.left = (20 + Math.random() * 60) + '%';
    document.body.appendChild(el);
    setTimeout(() => el.remove(), 2200);
  }}

  function sendChat() {{
    const inp = document.getElementById('chat-input');
    if (!inp.value.trim()) return;
    roomsRef.get(currentRoomId).get('chat').set({{ user: userName, text: inp.value, time: Date.now() }});
    inp.value = '';
  }}

  async function startCamera() {{
    myStream = await navigator.mediaDevices.getUserMedia({{ video: true, audio: true }});
    document.getElementById('local-cam').srcObject = myStream;
    const camPeer = new Peer();
    const roomNode = roomsRef.get(currentRoomId);
    camPeer.on('open', id => {{
      roomNode.get('camPeer').put({{ id }});
      roomNode.get('camPeer').on(d => {{
        if (d && d.id && d.id !== id) {{
          camPeer.call(d.id, myStream).on('stream', s => document.getElementById('remote-cam').srcObject = s);
        }}
      }});
    }});
    camPeer.on('call', call => {{
      call.answer(myStream);
      call.on('stream', s => document.getElementById('remote-cam').srcObject = s);
    }});
  }}

  function copyLink() {{ navigator.clipboard.writeText(window.location.href); alert("2 Soul Link copied! Valid for 24h."); }}
  function burnRoom() {{ if (confirm("Burn this room now?")) roomsRef.get(currentRoomId).put({{ burned: true }}); }}
  function leaveRoom() {{ location.href = window.location.pathname; }}
</script>
</body>
</html>"""
open("index.html", "a").write(p2b)
print("2 SOUL 100% READY!")
