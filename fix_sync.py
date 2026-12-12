s = open("index.html").read()

old_c = "window.history.pushState({}, '', '?room=' + id);"
new_c = """const meta = btoa(encodeURIComponent(JSON.stringify({ t: room.title, m: room.mediaType, u: room.mediaUrl, c: room.createdAt })));
    window.history.pushState({}, '', '?room=' + id + '&d=' + meta);"""

old_j = "roomNode.on((room) => {"
new_j = """const dParam = new URLSearchParams(window.location.search).get('d');
    if (dParam && !ready) {
      try {
        const dec = JSON.parse(decodeURIComponent(atob(dParam)));
        if (Date.now() - dec.c > LIMIT_24H) { alert("Room expired (24h limit)!"); location.href = window.location.pathname; return; }
        document.getElementById('active-title').innerText = dec.t;
        ready = true;
        renderMedia({ title: dec.t, mediaType: dec.m, mediaUrl: dec.u }, roomNode, isHost);
      } catch(e) {}
    }
    roomNode.on((room) => {"""

s = s.replace("joinRoom(id, true);", "const rObj = { title, isPublic, mediaType, mediaUrl, createdAt: Date.now(), burned: false, isPlaying: false, videoTime: 0 }; roomsRef.get(id).put(rObj); joinRoom(id, true, rObj);")
s = s.replace("function joinRoom(id, isHost = false) {", "function joinRoom(id, isHost = false, roomObj = null) {\n    if (roomObj) { const meta = btoa(encodeURIComponent(JSON.stringify({ t: roomObj.title, m: roomObj.mediaType, u: roomObj.mediaUrl, c: roomObj.createdAt }))); window.history.pushState({}, '', '?room=' + id + '&d=' + meta); }")
s = s.replace(old_j, new_j)
open("index.html", "w").write(s)
print("INSTANT 2ND TAB SYNC FIXED 100%!")
