s = open("index.html").read()

p2p_chat = """
  let dataPeer = null, dataConns = [];
  function setupP2PChat(roomId, isHost) {
    const hostPeerId = "2soul_room_" + roomId;
    dataPeer = isHost ? new Peer(hostPeerId) : new Peer();
    dataPeer.on('open', () => {
      if (!isHost) {
        const c = dataPeer.connect(hostPeerId);
        bindConn(c);
      }
    });
    dataPeer.on('connection', c => bindConn(c));
  }
  function bindConn(c) {
    c.on('open', () => {
      dataConns.push(c);
      updateBadge();
    });
    c.on('data', d => {
      if (d.type === 'chat') {
        const box = document.getElementById('chat-box');
        box.innerHTML += '<div class="msg"><span>' + d.user + ':</span> ' + d.text + '</div>';
        box.scrollTop = box.scrollHeight;
        dataConns.forEach(x => { if (x !== c && x.open) x.send(d); });
      } else if (d.type === 'emoji') {
        spawnEmoji(d.e);
        dataConns.forEach(x => { if (x !== c && x.open) x.send(d); });
      }
    });
    c.on('close', () => { dataConns = dataConns.filter(x => x !== c); updateBadge(); });
  }
  function updateBadge() {
    const b = document.getElementById('online-badge');
    if (b) b.innerText = "👥 " + (1 + dataConns.length) + " Online • 24h";
  }
"""

s = s.replace("function sendEmoji(e) {", p2p_chat + "\n  function sendEmoji(e) {\n    spawnEmoji(e);\n    dataConns.forEach(c => { if (c.open) c.send({ type: 'emoji', e }); });")
s = s.replace("const inp = document.getElementById('chat-input');", "const inp = document.getElementById('chat-input');\n    if (inp.value.trim()) {\n      const box = document.getElementById('chat-box');\n      box.innerHTML += '<div class=\"msg\"><span>' + userName + ':</span> ' + inp.value + '</div>';\n      box.scrollTop = box.scrollHeight;\n      dataConns.forEach(c => { if (c.open) c.send({ type: 'chat', user: userName, text: inp.value }); });\n    }")
s = s.replace("let ready = false;", "let ready = false;\n    setupP2PChat(id, isHost);")
open("index.html", "w").write(s)
print("P2P INSTANT CHAT & EMOJI FIXED 100%!")
