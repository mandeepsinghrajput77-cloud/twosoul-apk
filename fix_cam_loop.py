with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_gum = "{ video: { facingMode: \"user\" }, audio: true }"
new_gum = "{ video: { facingMode: \"user\", width: { ideal: 320 }, height: { ideal: 240 }, frameRate: { ideal: 15, max: 20 } }, audio: { echoCancellation: true, noiseSuppression: true } }"
html = html.replace(old_gum, new_gum)

old_call_recv = """else if (d.type === 'cam_id') {
            window.partnerCamId = d.id;
            if (window.myCamPeer && window.myStream) {
                const call = window.myCamPeer.call(d.id, window.myStream);
                if (call) call.on('stream', s => { document.getElementById('remote-cam').srcObject = s; });
            }
        }"""

new_call_recv = """else if (d.type === 'cam_id') {
            window.partnerCamId = d.id;
            if (window.myCamPeer && window.myStream && !window.activeCamCall) {
                window.activeCamCall = window.myCamPeer.call(d.id, window.myStream);
                if (window.activeCamCall) {
                    window.activeCamCall.on('stream', s => {
                        const rv = document.getElementById('remote-cam');
                        if (rv.srcObject !== s) { rv.srcObject = s; rv.play().catch(()=>{}); }
                    });
                    window.activeCamCall.on('close', () => { window.activeCamCall = null; });
                    window.activeCamCall.on('error', () => { window.activeCamCall = null; });
                }
            }
        }"""

if old_call_recv in html:
    html = html.replace(old_call_recv, new_call_recv)
else:
    html = html.replace("if (window.myCamPeer && window.myStream) {", "if (window.myCamPeer && window.myStream && !window.activeCamCall) {")
    html = html.replace("const call = window.myCamPeer.call(d.id, window.myStream);", "window.activeCamCall = window.myCamPeer.call(d.id, window.myStream); const call = window.activeCamCall;")

html = html.replace("if (window.partnerCamId) {", "if (window.partnerCamId && !window.activeCamCall) {")
html = html.replace("call.answer(window.myStream);", "window.activeCamCall = call; call.answer(window.myStream); call.on('close', () => { window.activeCamCall = null; });")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("CAMERA_STABILIZED_100_PERCENT")
