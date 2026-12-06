"""Apex Tax & Advisory social media builder.

Usage (from any directory):
    import sys; sys.path.insert(0, "/home/claude/apex-social/tools"); from apex import *

Feed posts are 1080x1350, Stories/Reels 1080x1920.
render_posts({"name": [html, ...]}, outdir)  -> JPGs  name_1.jpg ...
render_reel(scenes, outfile)                 -> MP4   (scenes = [(html, seconds), ...])
"""
import asyncio, base64, os, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "brand")
CHROME = "/usr/bin/google-chrome"

def _b64(p):
    return base64.b64encode(open(p, "rb").read()).decode()

DMS = _b64(f"{B}/dm-serif-display-latin-400-normal.woff2")
DMSI = _b64(f"{B}/dm-serif-display-latin-400-italic.woff2")
LOGO_W = _b64(f"{B}/logo_white.png")
LOGO_N = _b64(f"{B}/logo_navy.png")

NAVY, BLUE, GOLD, CREAM = "#1B2550", "#194379", "#C8A45C", "#F6F3EC"

def css(w=1080, h=1350):
    return f"""
@font-face{{font-family:'DMS';src:url(data:font/woff2;base64,{DMS})}}
@font-face{{font-family:'DMS';font-style:italic;src:url(data:font/woff2;base64,{DMSI})}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{w}px;height:{h}px}}
body{{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}}
.s{{position:relative;width:{w}px;height:{h}px;overflow:hidden;padding:{'150px 96px 0' if h>1500 else '96px 96px 0'}}}
.navy{{background:{NAVY};color:{CREAM}}}
.cream{{background:{CREAM};color:{NAVY}}}
.hatch::before{{content:'';position:absolute;right:-180px;top:-120px;width:760px;height:{h-450}px;
  background:repeating-linear-gradient(-62deg,rgba(255,255,255,.06) 0 2px,transparent 2px 14px);
  clip-path:polygon(55% 0,100% 0,100% 100%,0 100%);}}
.cream.hatch::before{{background:repeating-linear-gradient(-62deg,rgba(27,37,80,.06) 0 2px,transparent 2px 14px)}}
.logo{{height:76px;position:relative}}
.kick{{font-weight:600;letter-spacing:.22em;text-transform:uppercase;font-size:24px;color:{GOLD};position:relative}}
.cream .kick{{color:{BLUE}}}
.rule{{width:96px;height:3px;background:{GOLD};margin:36px 0;position:relative}}
h1{{font-family:'DMS';font-weight:400;font-size:124px;line-height:1.02;letter-spacing:-.01em;position:relative}}
h1 em,.navy h2 em{{font-style:italic;color:{GOLD}}}
h2{{font-family:'DMS';font-weight:400;font-size:96px;line-height:1.06;position:relative}}
.cream h2 em,.cream h1 em{{font-style:italic;color:{BLUE}}}
p.lead{{font-size:40px;line-height:1.45;font-weight:400;opacity:.88;max-width:860px;position:relative}}
.num{{font-family:'DMS';font-size:300px;line-height:.8;color:{GOLD};position:relative}}
.foot{{position:absolute;left:96px;right:96px;bottom:{'130' if h>1500 else '72'}px;display:flex;justify-content:space-between;align-items:center;
  font-size:24px;font-weight:500;letter-spacing:.04em;opacity:.75}}
.swipe{{font-weight:600;color:{GOLD};opacity:1}}
.list{{margin-top:44px;position:relative}}
.li{{display:flex;gap:28px;align-items:flex-start;padding:34px 0;border-top:1.5px solid rgba(27,37,80,.15)}}
.li:last-child{{border-bottom:1.5px solid rgba(27,37,80,.15)}}
.box{{flex:none;width:44px;height:44px;border:3px solid {BLUE};border-radius:8px;margin-top:4px;position:relative}}
.box::after{{content:'';position:absolute;left:11px;top:3px;width:12px;height:22px;border:solid {GOLD};border-width:0 5px 5px 0;transform:rotate(45deg)}}
.li b{{display:block;font-size:42px;font-weight:700;margin-bottom:6px}}
.li span{{font-size:31px;line-height:1.4;opacity:.78}}
.tag{{display:inline-block;padding:14px 26px;border:2px solid {GOLD};border-radius:999px;font-size:26px;font-weight:600;color:{GOLD};letter-spacing:.04em}}
.cta{{background:{GOLD};color:{NAVY};border:none}}
.row{{display:flex;gap:16px;flex-wrap:wrap;position:relative}}
"""

def logo(dark=True):
    return f"<img class='logo' src='data:image/png;base64,{LOGO_W if dark else LOGO_N}'>"

def foot(right="apexadvisory.co.tz"):
    return f"<div class='foot'><span>@apextaxtanzania</span><span class='{'swipe' if right=='Swipe →' else ''}'>{right}</span></div>"

def page(body, cls="navy hatch", w=1080, h=1350, right="apexadvisory.co.tz"):
    dark = cls.startswith("navy")
    return f"<html><head><style>{css(w,h)}</style></head><body><div class='s {cls}'>{logo(dark)}{body}{foot(right)}</div></body></html>"

# ---------- feed post templates ----------
def cover(kick, title, lead):
    return page(f"<div style='margin-top:200px'><div class='kick'>{kick}</div><div class='rule'></div><h1>{title}</h1>"
                f"<p class='lead' style='margin-top:44px'>{lead}</p></div>", right="Swipe →")

def checks(kick, items, n, total):
    rows = "".join(f"<div class='li'><div class='box'></div><div><b>{t}</b><span>{d}</span></div></div>" for t, d in items)
    return page(f"<div style='margin-top:110px'><div class='kick'>{kick}</div><div class='list'>{rows}</div></div>",
                "cream", right=f"{n:02d} / {total:02d}")

def cta(kick, h2, tag, n, total):
    return page(f"<div style='margin-top:230px'><div class='kick'>{kick}</div><div class='rule'></div><h2>{h2}</h2>"
                f"<div class='row' style='margin-top:64px;gap:20px'><span class='tag cta'>{tag}</span><span class='tag'>0715 738 559</span></div></div>",
                right=f"{n:02d} / {total:02d}")

def tip(n, h, body, cls="navy hatch"):
    return page(f"<div style='margin-top:230px'><div class='kick'>Apex tip · No. {n}</div><div class='rule'></div>"
                f"<h2 style='font-size:104px'>{h}</h2><p class='lead' style='margin-top:48px'>{body}</p></div>", cls)

def question(title, options):
    tags = "".join(f"<span class='tag'>{o}</span>" for o in options)
    return page(f"<div style='margin-top:200px'><div class='kick'>Quick question</div><div class='rule'></div>"
                f"<h1 style='font-size:118px'>{title}</h1><div class='row' style='margin-top:60px'>{tags}</div>"
                f"<p class='lead' style='margin-top:48px'>Comment A, B, C or D 👇</p></div>")

# ---------- reel frame templates (1080x1920) ----------
def rframe(body, cls="navy hatch"):
    return page(body, cls, 1080, 1920, right="0715 738 559")

def reel_hook(kick, title, lead):
    return rframe(f"<div style='margin-top:380px'><div class='kick'>{kick}</div><div class='rule'></div>"
                  f"<h1 style='font-size:150px'>{title}</h1><p class='lead' style='margin-top:50px;font-size:50px'>{lead}</p></div>")

def reel_item(i, title, desc):
    return rframe(f"<div style='margin-top:380px'><div class='num' style='font-size:420px'>0{i}</div><div class='rule'></div>"
                  f"<h1 style='font-size:130px'>{title}</h1><p class='lead' style='margin-top:44px;font-size:48px;opacity:.85'>{desc}</p></div>",
                  "cream hatch")

def reel_cta(kick, title, tag):
    return rframe(f"<div style='margin-top:420px'><div class='kick'>{kick}</div><div class='rule'></div>"
                  f"<h1 style='font-size:130px'>{title}</h1><div style='margin-top:70px;position:relative'>"
                  f"<span class='tag cta' style='font-size:44px;padding:26px 48px'>{tag}</span></div></div>")

# ---------- rendering ----------
async def _shots(items, w, h):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=CHROME)
        pg = await b.new_page(viewport={"width": w, "height": h})
        for html, path in items:
            await pg.set_content(html, wait_until="networkidle")
            await pg.evaluate("document.fonts.ready")
            await pg.screenshot(path=path)
        await b.close()

def render_posts(slides, outdir):
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    items, out = [], []
    for name, pages in slides.items():
        for i, html in enumerate(pages, 1):
            png = os.path.join(outdir, f"{name}_{i}.png"); items.append((html, png)); out.append(png)
    asyncio.run(_shots(items, 1080, 1350))
    jpgs = []
    for png in out:
        j = png[:-4] + ".jpg"; Image.open(png).convert("RGB").save(j, quality=92); os.remove(png); jpgs.append(j)
    return jpgs

def render_reel(scenes, outfile):
    """scenes: list of (html, seconds). Gentle push-in per scene, short fades, soft pad audio."""
    d = tempfile.mkdtemp()
    asyncio.run(_shots([(h, f"{d}/s{i}.png") for i, (h, _) in enumerate(scenes)], 1080, 1920))
    enc = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30"]
    parts = []
    for i, (_, dur) in enumerate(scenes):
        tmp, out = f"{d}/p{i}.tmp.mp4", f"{d}/p{i}.mp4"
        vf = (f"format=yuv420p,loop=-1:1,trim=duration={dur},setpts=PTS-STARTPTS,"
              f"zoompan=z='min(1+0.0012*on,1.06)':d=1:s=1080x1920:fps=30,"
              f"fade=t=out:st={dur-0.15}:d=0.15")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", f"{d}/s{i}.png",
                        "-vf", vf, "-t", str(dur)] + enc + [tmp], check=True)
        os.rename(tmp, out); parts.append(out)
    open(f"{d}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{d}/list.txt", "-c", "copy", f"{d}/silent.mp4"], check=True)
    total = sum(s for _, s in scenes)
    src = sum([["-f", "lavfi", "-i", f"sine=f={f}:d={total}"] for f in (220, 277.18, 329.63, 110)], [])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + src + ["-filter_complex",
                    f"[0][1][2][3]amix=inputs=4:normalize=0,volume=0.06,tremolo=f=2:d=0.3,lowpass=f=1400,afade=t=in:d=0.3,afade=t=out:st={total-2}:d=2[a]",
                    "-map", "[a]", "-c:a", "aac", f"{d}/pad.m4a"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/silent.mp4", "-i", f"{d}/pad.m4a", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-shortest", outfile], check=True)
    return outfile

def contact_sheet(paths, out, w=216):
    from PIL import Image
    ims = [Image.open(p) for p in paths]
    hs = [int(im.height * w / im.width) for im in ims]
    sheet = Image.new("RGB", (w * len(ims), max(hs)), "white")
    for i, (im, h) in enumerate(zip(ims, hs)):
        sheet.paste(im.convert("RGB").resize((w, h)), (i * w, 0))
    sheet.save(out); return out

def reel_frames(mp4, times, out):
    d = tempfile.mkdtemp(); ps = []
    for t in times:
        p = f"{d}/f{t}.png"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", mp4, "-frames:v", "1", p], check=True); ps.append(p)
    return contact_sheet(ps, out, 180)
