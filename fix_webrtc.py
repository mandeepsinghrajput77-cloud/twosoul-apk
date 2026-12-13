with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

ice_cfg = """{
  config: {
    iceServers: [
      { urls: 'stun:stun.l.' + 'google.com:19302' },
      { urls: 'stun:stun1.l.' + 'google.com:19302' },
      { urls: 'turn:openrelay.metered.ca:80', username: 'openrelayproject', credential: 'openrelayproject' },
      { urls: 'turn:openrelay.metered.ca:443', username: 'openrelayproject', credential: 'openrelayproject' },
      { urls: 'turn:openrelay.metered.ca:443?transport=tcp', username: 'openrelayproject', credential: 'openrelayproject' }
    ]
  }
}"""

html = html.replace("new Peer(hostPeerId)", f"new Peer(hostPeerId, {ice_cfg})")
html = html.replace("new Peer()", f"new Peer({ice_cfg})")
html = html.replace('new Peer("2soul_mv_" + currentRoomId)', f'new Peer("2soul_mv_" + currentRoomId, {ice_cfg})')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("FIXED_WEBRTC_SUCCESS")
