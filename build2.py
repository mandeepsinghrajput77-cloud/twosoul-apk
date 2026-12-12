u_gun = "".join(map(chr, [104,116,116,112,115,58,47,47,99,100,110,46,106,115,100,101,108,105,118,114,46,110,101,116,47,110,112,109,47,103,117,110,47,103,117,110,46,106,115]))
u_peer = "".join(map(chr, [104,116,116,112,115,58,47,47,117,110,112,107,103,46,99,111,109,47,112,101,101,114,106,115,64,49,46,53,46,50,47,100,105,115,116,47,112,101,101,114,106,115,46,109,105,110,46,106,115]))
r1 = "".join(map(chr, [104,116,116,112,115,58,47,47,103,117,110,45,109,97,110,104,97,116,116,97,110,46,104,101,114,111,107,117,97,112,112,46,99,111,109,47,103,117,110]))
r2 = "".join(map(chr, [104,116,116,112,115,58,47,47,112,101,101,114,46,119,97,108,108,105,101,46,105,111,47,103,117,110]))
yt_e = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,121,111,117,116,117,98,101,46,99,111,109,47,101,109,98,101,100,47]))
fb_e = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,102,97,99,101,98,111,111,107,46,99,111,109,47,112,108,117,103,105,110,115,47,118,105,100,101,111,46,112,104,112,63,104,114,101,102,61]))
gv_e = "".join(map(chr, [104,116,116,112,115,58,47,47,100,111,99,115,46,103,111,111,103,108,101,46,99,111,109,47,103,118,105,101,119,63,117,114,108,61]))
mp4_d = "".join(map(chr, [104,116,116,112,115,58,47,47,99,111,109,109,111,110,100,97,116,97,115,116,111,114,97,103,101,46,103,111,111,103,108,101,97,112,105,115,46,99,111,109,47,103,116,118,45,118,105,100,101,111,115,45,98,117,99,107,101,116,47,115,97,109,112,108,101,47,66,105,103,66,117,99,107,66,117,110,110,121,46,109,112,52]))

p2a = f"""<script src="{u_gun}"></script>
<script src="{u_peer}"></script>
<script>
  const gun = Gun(['{r1}', '{r2}']);
  const roomsRef = gun.get('2soul_v2_rooms_2026');
  let currentRoomId = null, peer = null, myStream = null, localMovieStream = null;
  const userName = "Soul_" + Math.floor(100 + Math.random() * 900);
  const LIMIT_24H = 24 * 60 * 60 * 1000;

  function toggleInput() {{
    const type = document.getElementById('media-type').value;
    document.getElementById('media-url').classList.toggle('hidden', type === 'local_video');
    document.getElementById('local-file').classList.toggle('hidden', type !== 'local_video');
  }}

  window.onload = () => {{
    const roomId = new URLSearchParams(window.location.search).get('room');
    roomId ? joinRoom(roomId) : loadPublicRooms();
  }};

  function loadPublicRooms() {{
    const list = document.getElementById('public-rooms-list');
    const rendered = {{}};
    roomsRef.map().on((room, id) => {{
      if (!room || room.burned || !room.isPublic) {{
        const el = document.getElementById('room-' + id);
        if (el) el.remove();
        return;
      }}
      if (Date.now() - room.createdAt > LIMIT_24H) {{
        roomsRef.get(id).put({{ burned: true }});
        return;
      }}
      if (!rendered[id]) {{
        rendered[id] = true;
        if (list.innerHTML.includes('Scanning')) list.innerHTML = '';
        const hrs = Math.max(1, Math.round(24 - (Date.now() - room.createdAt) / 3600000));
        const div = document.createElement('div');
        div.id = 'room-' + id;
        div.className = 'room-item';
        div.innerHTML = '<div><strong>' + room.title + '</strong><div style="font-size:0.8rem;color:#94a3b8;">' + room.mediaType.toUpperCase() + ' • ' + hrs + 'h left</div></div><button style="width:auto;padding:6px 14px;" onclick="joinRoom(\\'' + id + '\\')">Join</button>';
        list.prepend(div);
      }}
    }});
  }}

  function createRoom() {{
    const title = document.getElementById('room-title').value || "2 Soul Live Room";
    const isPublic = document.getElementById('room-privacy').value === 'true';
    const mediaType = document.getElementById('media-type').value;
    const mediaUrl = document.getElementById('media-url').value || "{mp4_d}";
    const id = Math.random().toString(36).substring(2, 9);
    roomsRef.get(id).put({{ title, isPublic, mediaType, mediaUrl, createdAt: Date.now(), burned: false, isPlaying: false, videoTime: 0 }});
    joinRoom(id, true);
  }}
"""
open("index.html", "a").write(p2a)
print("Part 2A Done!")
