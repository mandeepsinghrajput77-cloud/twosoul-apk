s = open("index.html").read()

ig_js = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,105,110,115,116,97,103,114,97,109,46,99,111,109,47,101,109,98,101,100,46,106,115]))
fb_v = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,102,97,99,101,98,111,111,107,46,99,111,109,47,112,108,117,103,105,110,115,47,118,105,100,101,111,46,112,104,112,63,104,114,101,102,61]))
fb_p = "".join(map(chr, [104,116,116,112,115,58,47,47,119,119,119,46,102,97,99,101,98,111,111,107,46,99,111,109,47,112,108,117,103,105,110,115,47,112,111,115,116,46,112,104,112,63,104,114,101,102,61]))

i1 = s.find("else if (room.mediaType === 'social')")
i2 = s.find("else if (room.mediaType === 'url_video')")

new_social = f"""else if (room.mediaType === 'social') {{
      if (u.includes("instagram.com")) {{
        const cleanIg = u.split("?")[0].replace(/\\/$/, "");
        box.innerHTML = '<div style="background:#fff;padding:5px;max-height:430px;overflow-y:auto;"><blockquote class="instagram-media" data-instgrm-permalink="' + cleanIg + '/" data-instgrm-version="14" style="width:100%;margin:0;"></blockquote></div>';
        if (!window.instgrm) {{
          const sc = document.createElement('script');
          sc.src = "{ig_js}";
          sc.async = true;
          document.body.appendChild(sc);
        }} else {{ window.instgrm.Embeds.process(); }}
      }} else if (u.includes("facebook.com") || u.includes("fb.watch")) {{
        const isVid = u.includes("video") || u.includes("reel") || u.includes("watch");
        const ep = isVid ? "{fb_v}" : "{fb_p}";
        box.innerHTML = '<iframe src="' + ep + encodeURIComponent(u) + '&width=350&show_text=true" width="100%" height="380" style="border:none;overflow:hidden;background:#fff;" scrolling="no" frameborder="0" allowFullScreen="true"></iframe>';
      }} else {{
        box.innerHTML = '<img src="' + u + '" style="width:100%;max-height:300px;object-fit:contain;" />';
      }}
    }} """

if i1 != -1 and i2 != -1:
    open("index.html", "w").write(s[:i1] + new_social + s[i2:])
    print("INSTA & FB OFFICIAL EMBEDS FIXED 100%!")
