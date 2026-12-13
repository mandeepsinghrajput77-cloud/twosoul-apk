with open("index.html", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Sync Video बटन जोड़ें
old_media_div = '<div id="media-box"></div>'
new_media_div = '<div id="media-box"></div>\n<button id="sync-btn" class="primary" style="width:100%;margin-top:8px;background:#0ea5e9;color:#fff;font-weight:bold;" onclick="syncVideoNow()">🔄 Sync Video for Everyone</button>'
if 'id="sync-btn"' not in code:
    code = code.replace(old_media_div, new_media_div, 1)

# 2. YouTube IFrame API स्क्रिप्ट जोड़ें
if 'https://youtube.com' not in code:
    code = code.replace('</head>', '<script src="https://youtube.com"></script>\n</head>', 1)

# 3. bindConn में कैमरा सिग्नल और वीडियो सिंक जोड़ें
old_bind = "else if (d.type === 'link') { openInMiniBrowser(d.url, true); dataConns.forEach(x => { if (x !== c && x.open) x.send(d); }); }"
new_bind = """else if (d.type === 'link') { openInMiniBrowser(d.url, true); dataConns.forEach(x => { if (x !== c && x.open) x.send(d); }); }
            else if (d.type === 'cam_id') {
                window.partnerCamId = d.id;
                if (window.myCamPeer && window.myStream) {
                    const call = window.myCamPeer.call(d.id, window.myStream);
                    if (call) call.on('stream', s => { document.getElementById('remote-cam').srcObject = s; });
                }
            }
            else if (d.type === 'sync_yt') {
                applyVideoSync(d.time, d.playing);
            }"""
if "d.type === 'cam_id'" not in code:
    code = code.replace(old_bind, new_bind, 1)

# 4. renderMedia में YouTube API प्लेयर और सिंक फंक्शन अपडेट करें
old_yt = """    if (room.mediaType === 'youtube') {
        const m = u.match(/(?:v=|youtu\\.be\\/|embed\\/|shorts\\/)([\\w-]{11})/);
        const vidId = m ? m[1] : "dQw4w9WgXcQ";
        box.innerHTML = '<iframe width="100%" height="230" src="https://youtube.com' + vidId + '?autoplay=1&playsinline=1" frameborder="0" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>';
    }"""

new_yt = """    if (room.mediaType === 'youtube') {
        const m = u.match(/(?:v=|youtu\\.be\\/|embed\\/|shorts\\/)([\\w-]{11})/);
        const vidId = m ? m[1] : "dQw4w9WgXcQ";
        box.innerHTML = '<div id="yt-player" style="width:100%;height:230px;"></div>';
        setTimeout(() => {
            if (window.YT && YT.Player) {
                window.ytPlayer = new YT.Player('yt-player', {
                    height: '230', width: '100%', videoId: vidId,
                    playerVars: { autoplay: 1, playsinline: 1, rel: 0 }
                });
            } else {
                box.innerHTML = '<iframe id="yt-iframe" width="100%" height="230" src="https://youtube.com' + vidId + '?enablejsapi=1&autoplay=1&playsinline=1" frameborder="0" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>';
            }
        }, 500);
    }"""

if old_yt in code:
    code = code.replace(old_yt, new_yt, 1)

# 5. startCamera को सुधारें ताकि दोनों फोन आपस में सही से जुड़ें
old_cam_start = code.find("async function startCamera()")
old_cam_end = code.find("function copyLink()")
if old_cam_start != -1 and old_cam_end != -1:
    new_cam_code = """function syncVideoNow() {
    let t = 0, playing = true;
    if (window.ytPlayer && typeof window.ytPlayer.getCurrentTime === 'function') {
        t = window.ytPlayer.getCurrentTime();
        playing = (window.ytPlayer.getPlayerState() === 1);
    } else {
        const v = document.querySelector('#media-box video');
        if (v) { t = v.currentTime; playing = !v.paused; }
    }
    dataConns.forEach(c => { if (c.open) c.send({ type: 'sync_yt', time: t, playing: playing }); });
    if (typeof roomsRef !== 'undefined' && currentRoomId) {
        roomsRef.get(currentRoomId).get('syncState').put({ time: t, playing: playing, ts: Date.now() });
    }
    alert("✅ Video Synced with Partner!");
}

function applyVideoSync(t, playing) {
    if (window.ytPlayer && typeof window.ytPlayer.seekTo === 'function') {
        window.ytPlayer.seekTo(t, true);
        if (playing) window.ytPlayer.playVideo(); else window.ytPlayer.pauseVideo();
    } else {
        const v = document.querySelector('#media-box video');
        if (v) { v.currentTime = t; if (playing) v.play(); else v.pause(); }
    }
}

async function startCamera() {
    try {
        window.myStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "user" }, audio: true });
        const localVid = document.getElementById('local-cam');
        localVid.srcObject = window.myStream;
        localVid.muted = true;

        window.myCamPeer = new Peer();
        window.myCamPeer.on('call', call => {
            call.answer(window.myStream);
            call.on('stream', s => {
                document.getElementById('remote-cam').srcObject = s;
            });
        });

        window.myCamPeer.on('open', id => {
            dataConns.forEach(c => { if (c.open) c.send({ type: 'cam_id', id: id }); });
            setInterval(() => {
                dataConns.forEach(c => { if (c.open) c.send({ type: 'cam_id', id: id }); });
            }, 3000);
            if (window.partnerCamId) {
                const call = window.myCamPeer.call(window.partnerCamId, window.myStream);
                if (call) call.on('stream', s => { document.getElementById('remote-cam').srcObject = s; });
            }
        });
    } catch (err) {
        alert("Camera/Mic permission allow karein: " + err.message);
    }
}

"""
    code = code[:old_cam_start] + new_cam_code + code[old_cam_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(code)

print("✅ SUCCESS: Camera & Video Sync Fixed!")
