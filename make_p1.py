h1 = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="manifest" href="/manifest.json" />
  <meta name="theme-color" content="#38bdf8" />
  <title>2 Soul - 24h Live Connection</title>
  <style>
    * { box-sizing: border-box; font-family: system-ui, sans-serif; margin: 0; padding: 0; }
    body { background: #0f172a; color: #f8fafc; padding: 14px 14px 75px 14px; }
    .container { max-width: 600px; margin: auto; }
    header { display: flex; justify-content: space-between; align-items: center; padding-bottom: 12px; border-bottom: 1px solid #1e293b; }
    h1 { font-size: 1.5rem; color: #38bdf8; }
    .badge { background: #ef4444; font-size: 0.75rem; padding: 3px 8px; border-radius: 12px; font-weight: bold; }
    .card { background: #1e293b; padding: 14px; border-radius: 12px; margin-top: 14px; }
    input, select, button { width: 100%; padding: 11px; margin-top: 8px; border-radius: 8px; border: none; font-size: 0.95rem; }
    input, select { background: #0f172a; color: white; border: 1px solid #334155; }
    button { background: #38bdf8; color: #0f172a; font-weight: bold; cursor: pointer; }
    button.danger { background: #ef4444; color: white; }
    button.secondary { background: #334155; color: white; }
    .feed-item { display: flex; justify-content: space-between; align-items: center; background: #1e293b; padding: 14px; border-radius: 12px; margin-top: 10px; border-left: 4px solid #38bdf8; cursor: pointer; }
    .hidden { display: none !important; }
    .bottom-nav { position: fixed; bottom: 0; left: 0; right: 0; background: #1e293b; border-top: 1px solid #334155; display: flex; gap: 10px; padding: 10px 14px; z-index: 100; }
    .bottom-nav button { margin-top: 0; flex: 1; }
    .video-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 10px; }
    video.cam { width: 100%; height: 120px; background: #000; border-radius: 8px; object-fit: cover; }
    #media-box { width: 100%; margin-top: 10px; border-radius: 8px; overflow: hidden; background: #000; }
    .emoji-bar { display: flex; justify-content: space-around; margin-top: 8px; }
    .emoji-btn { width: auto; padding: 6px 12px; font-size: 1.2rem; background: #0f172a; border: 1px solid #334155; border-radius: 20px; }
    .fly-emoji { position: fixed; bottom: 80px; font-size: 2rem; pointer-events: none; animation: flyUp 2.2s ease-out forwards; z-index: 999; }
    @keyframes flyUp { 0% { transform: translateY(0) scale(0.8); opacity: 1; } 100% { transform: translateY(-350px) scale(1.4); opacity: 0; } }
    #chat-box { height: 160px; overflow-y: auto; background: #0f172a; padding: 10px; border-radius: 8px; margin-top: 10px; font-size: 0.9rem; }
    .msg { margin-bottom: 6px; }
    .msg span { color: #38bdf8; font-weight: bold; }
  </style>
</head>
"""
open("index.html", "w").write(h1)
print("Part 1 Done!")
