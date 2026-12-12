yt_e = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,121,111,117,116,117,98,101,46,99,111,109,47,101,109,98,101,100,47]))
gv_e = "".join(map(chr, [104,116,116,112,115,58,47,47,100,111,99,115,46,103,111,111,103,108,101,46,99,111,109,47,103,118,105,101,119,63,117,114,108,61]))

h4 = f"""  function joinRoom(id, isHost = false, roomObj = null) {{
    currentRoomId = id;
    document.getElementById('feed-view').classList.add('hidden');
    document.getElementById('create-view').classList.add('hidden');
    document.getElementById('room-view').classList.remove('hidden');
    document.getElementById('bottom-nav').innerHTML = '<button class="secondary" onclick="leaveRoom()">⬅ Back to Public Feed</button><button onclick="copyLink()">🔗 Copy Link</button>';

    const roomNode = roomsRef.get(id);
    let ready = false;

    if (roomObj) {{
      const meta = btoa(encodeURIComponent(JSON.stringify({{ t: roomObj.title, m: roomObj.mediaType, u: roomObj.mediaUrl, c: roomObj.createdAt }})));
      shareQuery = '?room=' + id + '&d=' + meta;
      if (!location.href.includes('localhost')) window.history.pushState({{}}, '', shareQuery);
      document.getElementById('active-title').innerText = roomObj.title;
      ready = true;
      renderMedia(roomObj, roomNode, isHost);
    }} else {{
      const dParam = new URLSearchParams(window.location.search).get('d');
      shareQuery = window.location.search || ('?room=' + id);
      if (dParam) {{
        try {{
          const dec = JSON.parse(decodeURIComponent(atob(dParam)));
          if (Date.now() - dec.c > LIMIT_24H) {{ alert("Link expired (24h limit)!"); leaveRoom(); return; }}
          document.getElementById('active-title').innerText = dec.t;
          ready = true;
          renderMedia({{ title: dec.t, mediaType: dec.m, mediaUrl: dec.u }}, roomNode, false);
        }} catch(e) {{}}
      }}
    }}

    roomNode.on((room) => {{
      if (!room) return;
      if (room.burned || (Date.now() - room.createdAt > LIMIT_24H)) {{
        alert("Room expired or burned!");
        leaveRoom();
        return;
      }}
      if (!ready && room.title) {{
        ready = true;
        document.getElementById('active-title').innerText = room.title;
        renderMedia(room, roomNode, false);
      }}
    }});

    const hostPeerId = "2soul_v3_" + id;
    dataPeer = isHost ? new Peer(hostPeerId) : new Peer();
    dataPeer.on('open', () => {{
      if (!isHost) {{
        bindConn(dataPeer.connect(hostPeerId));
        setInterval(() => {{ if (dataConns.length === 0) bindConn(dataPeer.connect(hostPeerId)); }}, 2500);
      }}
    }});
    dataPeer.on('connection', c => bindConn(c));
  }}

  function bindConn(c) {{
    c.on('open', () => {{ dataConns.push(c); updateBadge(); }});
    c.on('data', d => {{
      if (d.type === 'chat') {{ appendChat(d.user, d.text); dataConns.forEach(x => {{ if (x !== c && x.open) x.send(d); }}); }}
      else if (d.type === 'emoji') {{ spawnEmoji(d.e); dataConns.forEach(x => {{ if (x !== c && x.open) x.send(d); }}); }}
    }});
    c.on('close', () => {{ dataConns = dataConns.filter(x => x !== c); updateBadge(); }});
  }}

  function updateBadge() {{
    const b = document.getElementById('online-badge');
    if (b) b.innerText = "👥 " + (1 + dataConns.length) + " Online • 24h";
  }}

  function renderMedia(room, roomNode, isHost) {{
    const box = document.getElementById('media-box');
    const u = room.mediaUrl.trim();
    if (room.mediaType === 'youtube') {{
      const m = u.match(/(?:v=|youtu\\.be\\/|embed\\/|shorts\\/)([\\w-]{{11}})/);
      const vidId = m ? m[1] : "dQw4w9WgXcQ";
      box.innerHTML = '<iframe width="100%" height="230" src="{yt_e}' + vidId + '?autoplay=1&playsinline=1" frameborder="0" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>';
    }} else if (room.mediaType === 'url_video') {{
      box.innerHTML = '<video width="100%" controls src="' + u + '"></video>';
    }} else if (room.mediaType === 'local_video') {{
      const file = document.getElementById('local-file').files[0];
      if (isHost && file) {{
        box.innerHTML = '<video id="local-movie" width="100%" controls src="' + URL.createObjectURL(file) + '"></video>';
        const vid = document.getElementById('local-movie');
        vid.onplay = () => {{
          const st = vid.captureStream ? vid.captureStream() : vid.mozCaptureStream();
          new Peer("2soul_mv_" + currentRoomId).on('call', call => call.answer(st));
        }};
      }} else {{
        box.innerHTML = '<video id="remote-movie" width="100%" controls autoplay playsinline></video><p style="padding:8px;font-size:0.85rem;color:#38bdf8;">Connecting to Host stream...</p>';
        const gp = new Peer();
        gp.on('open', () => {{
          const call = gp.call("2soul_mv_" + currentRoomId, new MediaStream());
          if (call) call.on('stream', s => document.getElementById('remote-movie').srcObject = s);
        }});
      }}
    }} else if (room.mediaType === 'book') {{
      box.innerHTML = '<iframe src="{gv_e}' + encodeURIComponent(u) + '&embedded=true" style="width:100%;height:300px;border:none;"></iframe>';
    }} else {{
      box.innerHTML = '<img src="' + u + '" style="width:100%;max-height:300px;object-fit:contain;" />';
    }}
  }}

  function sendEmoji(e) {{ spawnEmoji(e); dataConns.forEach(c => {{ if (c.open) c.send({{ type: 'emoji', e }}); }}); }}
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
    appendChat(userName, inp.value);
    dataConns.forEach(c => {{ if (c.open) c.send({{ type: 'chat', user: userName, text: inp.value }}); }});
    inp.value = '';
  }}
  function appendChat(u, t) {{
    const box = document.getElementById('chat-box');
    box.innerHTML += '<div class="msg"><span>' + u + ':</span> ' + t + '</div>';
    box.scrollTop = box.scrollHeight;
  }}

  async function startCamera() {{
    myStream = await navigator.mediaDevices.getUserMedia({{ video: true, audio: true }});
    document.getElementById('local-cam').srcObject = myStream;
    const camPeer = new Peer();
    const roomNode = roomsRef.get(currentRoomId);
    camPeer.on('open', id => {{
      roomNode.get('camPeer').put({{ id }});
      roomNode.get('camPeer').on(d => {{
        if (d && d.id && d.id !== id) camPeer.call(d.id, myStream).on('stream', s => document.getElementById('remote-cam').srcObject = s);
      }});
    }});
    camPeer.on('call', call => {{ call.answer(myStream); call.on('stream', s => document.getElementById('remote-cam').srcObject = s); }});
  }}

  function copyLink() {{ navigator.clipboard.writeText(LIVE_HOST + shareQuery); alert("Clean 2 Soul Link copied!"); }}
  function burnRoom() {{ if (confirm("Burn this room now?")) roomsRef.get(currentRoomId).put({{ burned: true }}); }}
  function leaveRoom() {{ location.href = LIVE_HOST; }}
</script>
</body>
</html>"""
open("index.html", "a").write(h4)
open("www/index.html", "w").write(open("index.html").read())
print("ALL 4 PARTS DONE!")
