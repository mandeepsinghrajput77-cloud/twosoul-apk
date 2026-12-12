s = open("index.html").read()

btn = '<button class="secondary" onclick="startCamera()">📹 Turn On Camera & Mic</button>\n      <button onclick="startScreenShare()">🖥️ Share Screen (Any App)</button>'
s = s.replace('<button class="secondary" onclick="startCamera()">📹 Turn On Camera & Mic</button>', btn)

screen_js = """async function startScreenShare() {
    try {
      const scrStream = await navigator.mediaDevices.getDisplayMedia({ video: true, audio: true });
      const box = document.getElementById('media-box');
      box.innerHTML = '<video id="screen-vid" width="100%" autoplay muted playsinline></video>';
      document.getElementById('screen-vid').srcObject = scrStream;
      initStream(roomsRef.get(currentRoomId), scrStream);
      alert("Screen Share Live! Ab apne phone mein koi bhi app kholo.");
    } catch (e) {
      alert("Screen share cancelled ya is browser mein supported nahi hai.");
    }
  }
  async function startCamera() {"""

s = s.replace("async function startCamera() {", screen_js)
open("index.html", "w").write(s)
print("SCREEN SHARE ADDED 100%!")
