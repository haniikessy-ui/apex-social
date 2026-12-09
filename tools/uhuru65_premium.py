import sys, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apex import DMS, DMSI, LOGO_W, CHROME
from apex import _shots

GREEN, BLACK, YELLOW, BLUE = "#1EB53A", "#0b0b0b", "#FCD116", "#00A3DD"

def mountain_svg(w, h):
    # Layered Kilimanjaro silhouette: Kibo (flat broad summit, snow cap) + Mawenzi (jagged, left)
    return f"""
<svg width="{w}" height="{h}" viewBox="0 0 1080 700" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:0;bottom:0">
 <defs>
  <linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a74"/><stop offset="1" stop-color="#121a3d"/></linearGradient>
  <linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2552"/><stop offset="1" stop-color="#0a1029"/></linearGradient>
  <linearGradient id="m3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1736"/><stop offset="1" stop-color="#05081a"/></linearGradient>
  <linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf6ea"/><stop offset="1" stop-color="#c9c3b6" stop-opacity=".0"/></linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9C77B" stop-opacity="0"/><stop offset=".5" stop-color="#F3D58C" stop-opacity=".9"/><stop offset="1" stop-color="#E9C77B" stop-opacity="0"/></linearGradient>
 </defs>
 <!-- far range -->
 <path d="M0 470 L120 430 L240 455 L330 420 L420 445 L520 400 L640 430 L760 405 L880 440 L1000 415 L1080 430 L1080 700 L0 700Z" fill="url(#m1)" opacity=".55"/>
 <!-- Kilimanjaro: Mawenzi (left, jagged) and Kibo (right, broad flat dome) -->
 <path d="M0 560 L150 500 L260 420 L300 360 L318 372 L335 330 L352 352 L372 318 L392 356 L420 380 L470 360
          L540 300 L600 262 L660 248 L740 246 L800 258 L860 290 L930 340 L1000 400 L1080 450 L1080 700 L0 700Z" fill="url(#m2)"/>
 <!-- snow cap on Kibo -->
 <path d="M600 262 L660 248 L740 246 L800 258 L835 276 L812 282 L790 274 L768 290 L742 278 L718 296 L694 280 L672 294 L650 282 L628 296 L612 284 L590 290Z" fill="url(#snow)"/>
 <!-- gold rim light on summit ridge -->
 <path d="M540 300 L600 262 L660 248 L740 246 L800 258 L860 290" fill="none" stroke="url(#rim)" stroke-width="2.4"/>
 <!-- foreground savannah -->
 <path d="M0 610 C160 585 300 600 440 590 C600 578 760 600 900 588 C980 582 1040 590 1080 586 L1080 700 L0 700Z" fill="url(#m3)"/>

</svg>"""

def torch(x, y, s=1.0):
    # Mwenge wa Uhuru: stylised flame with glow
    return f"""
<div style="position:absolute;left:{x}px;top:{y}px;width:{int(600*s)}px;height:{int(600*s)}px;transform:translate(-50%,-50%);
 background:radial-gradient(circle, rgba(255,214,120,.55) 0%, rgba(255,180,80,.22) 18%, rgba(255,170,60,.08) 38%, transparent 62%);"></div>
<svg style="position:absolute;left:{x - 22*s}px;top:{y - 70*s}px" width="{44*s}" height="{90*s}" viewBox="0 0 44 90">
 <defs><linearGradient id="fl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#F28C28"/><stop offset=".55" stop-color="#FFC94A"/><stop offset="1" stop-color="#FFF3C4"/></linearGradient></defs>
 <path d="M22 2 C30 18 40 26 38 44 C36 58 28 64 22 64 C14 64 6 57 6 45 C6 34 14 30 16 18 C18 26 22 28 22 2Z" fill="url(#fl)"/>
 <path d="M22 24 C26 34 30 38 29 46 C28 54 25 57 22 57 C18 57 15 53 15 47 C15 41 19 38 20 32Z" fill="#FFF7DA" opacity=".9"/>
 <path d="M14 64 L30 64 L26 88 L18 88Z" fill="#C8A45C"/>
</svg>"""

def rays(x, y, h):
    return (f"<div style='position:absolute;left:{x-700}px;top:{y-1400}px;width:1400px;height:1400px;"
            f"background:conic-gradient(from 180deg at 50% 100%, transparent 0deg, rgba(255,214,140,.0) 150deg, rgba(255,214,140,.10) 165deg, transparent 170deg,"
            f" rgba(255,214,140,.07) 176deg, transparent 180deg, rgba(255,214,140,.07) 184deg, transparent 190deg, rgba(255,214,140,.10) 195deg, rgba(255,214,140,0) 210deg, transparent 360deg);"
            f"-webkit-mask:linear-gradient(to top, #000 0%, rgba(0,0,0,.6) 45%, transparent 85%);mask:linear-gradient(to top, #000 0%, rgba(0,0,0,.6) 45%, transparent 85%)'></div>")

def ribbon():
    return (f"<div style='display:flex;height:10px;width:220px;border-radius:2px;overflow:hidden;box-shadow:0 0 18px rgba(0,0,0,.4)'>"
            f"<div style='flex:3;background:{GREEN}'></div><div style='flex:1;background:{YELLOW}'></div>"
            f"<div style='flex:2.4;background:{BLACK}'></div><div style='flex:1;background:{YELLOW}'></div>"
            f"<div style='flex:3;background:{GREEN}'></div></div>")

def design(w, h):
    tall = h > 1500
    num = 520 if tall else 430
    top65 = 380 if tall else 205
    title_top = top65 + int(num * 0.86)
    mh = 980 if tall else 700
    torch_y = h - mh + int(262*mh/700)
    sc = mh/700; torch_x = int(700*sc - (1080*sc-1080)/2)
    stars = "".join(
        f"<i style='left:{(i*137)%w}px;top:{(i*89)%int(h*.55)}px;opacity:{.25+((i*7)%10)/18:.2f};width:{1+(i%3)}px;height:{1+(i%3)}px'></i>"
        for i in range(70))
    return f"""<html><head><style>
@font-face{{font-family:'DMS';src:url(data:font/woff2;base64,{DMS})}}
@font-face{{font-family:'DMS';font-style:italic;src:url(data:font/woff2;base64,{DMSI})}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{w}px;height:{h}px;background:#060a1c}}
body{{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased;color:#F6F3EC}}
.c{{position:relative;width:{w}px;height:{h}px;overflow:hidden;
  background:radial-gradient(120% 70% at 65% 62%, #2b3f86 0%, #17214d 38%, #0a1030 70%, #050817 100%)}}
.stars i{{position:absolute;border-radius:50%;background:#fff}}
.grain{{position:absolute;inset:0;opacity:.18;mix-blend-mode:overlay;pointer-events:none}}
.frame{{position:absolute;inset:36px;border:1.5px solid rgba(214,180,110,.55);pointer-events:none}}
.frame:after{{content:'';position:absolute;inset:8px;border:1px solid rgba(214,180,110,.22)}}
.logo{{position:absolute;left:84px;top:84px;height:64px}}
.kick{{position:absolute;right:84px;top:100px;font-size:20px;letter-spacing:.42em;text-transform:uppercase;color:#D9BC7A;font-weight:600}}
.n65{{position:absolute;left:0;right:0;top:{top65}px;text-align:center;font-family:'DMS';font-size:{num}px;line-height:.86;letter-spacing:-.04em;
  background:linear-gradient(175deg,#FFF4D2 0%,#F1D592 18%,#C99B47 42%,#8E6424 58%,#E6C47C 74%,#FFF0C6 88%,#B98A3C 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 18px 40px rgba(0,0,0,.55)) drop-shadow(0 0 30px rgba(240,200,120,.18))}}
.over{{position:absolute;left:0;right:0;top:{top65-56}px;text-align:center;font-size:22px;letter-spacing:.6em;text-transform:uppercase;color:#E8CF94;font-weight:600}}
.title{{position:absolute;left:0;right:0;top:{title_top}px;text-align:center}}
.title h1{{font-family:'DMS';font-weight:400;font-size:{86 if tall else 74}px;line-height:1.05;letter-spacing:-.005em}}
.title h1 em{{font-style:italic;color:#EBCB86}}
.title .dates{{margin-top:26px;font-size:20px;letter-spacing:.5em;text-transform:uppercase;color:rgba(246,243,236,.78);font-weight:500}}
.rib{{display:flex;justify-content:center;margin-top:30px}}
.foot{{position:absolute;left:84px;right:84px;bottom:84px;display:flex;justify-content:space-between;align-items:flex-end;font-size:19px;letter-spacing:.14em;text-transform:uppercase;color:rgba(246,243,236,.82)}}
.foot b{{font-family:'DMS';font-weight:400;font-size:{36 if tall else 30}px;letter-spacing:0;text-transform:none;color:#F6F3EC;display:block;margin-bottom:6px}}
.foot .r{{text-align:right}}
</style></head><body><div class="c">
<div class="stars">{stars}</div>
{rays(torch_x, torch_y, h)}
{torch(torch_x, torch_y, 1.35 if tall else 1.1)}
{mountain_svg(w, mh)}
<svg class="grain" width="{w}" height="{h}"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .6 0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>
<div class="frame"></div>
<img class="logo" src="data:image/png;base64,{LOGO_W}">
<div class="kick">9 · XII · 2026</div>
<div class="over">Miaka</div>
<div class="n65">65</div>
<div class="title">
 <h1>ya <em>Uhuru</em> wa Tanganyika</h1>
 <div class="dates">1961 &nbsp;—&nbsp; 2026</div>
 <div class="rib">{ribbon()}</div>
</div>
<div class="foot">
 <div><b>Heri ya Siku ya Uhuru</b>Uhuru na Umoja</div>
 <div class="r"><b>Apex Tax &amp; Advisory</b>@apextaxtanzania</div>
</div>
</div></body></html>"""

if __name__ == "__main__":
    from PIL import Image
    out = "/home/claude/apex-social/posts"
    jobs = [(design(1080, 1350), f"{out}/uhuru65p_1.png", 1080, 1350), (design(1080, 1920), f"{out}/uhuru65p_story.png", 1080, 1920)]
    for html, p, w, h in jobs:
        asyncio.run(_shots([(html, p)], w, h))
        Image.open(p).convert("RGB").save(p[:-4] + ".jpg", quality=94); os.remove(p)
    a = Image.open(f"{out}/uhuru65p_1.jpg"); b = Image.open(f"{out}/uhuru65p_story.jpg")
    a.save("/home/claude/work/u_feed_full.png")
    s = Image.new("RGB", (540 + 20 + 383, 680), "white"); s.paste(a.resize((540, 675)), (0, 0)); s.paste(b.resize((383, 680)), (560, 0))
    s.save("/home/claude/work/u_check.png")
