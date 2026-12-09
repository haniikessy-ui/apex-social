import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apex import *
from apex import _shots

GREEN, BLACK, YELLOW = "#1EB53A", "#111111", "#FCD116"

def stripe(h):
    # Tanganyika colours: green / gold edge / black / gold edge / green
    return (f"<div style='position:absolute;left:0;right:0;bottom:0;height:{h}px;display:flex;flex-direction:column'>"
            f"<div style='flex:3;background:{GREEN}'></div><div style='flex:.5;background:{YELLOW}'></div>"
            f"<div style='flex:2;background:{BLACK}'></div><div style='flex:.5;background:{YELLOW}'></div>"
            f"<div style='flex:3;background:{GREEN}'></div></div>")

def poster(w, h, top, num, title, lead, foot_bottom):
    return f"""<html><head><style>{css(w,h)}
.big65{{font-family:'DMS';font-size:{num}px;line-height:.82;color:{GOLD};position:relative;letter-spacing:-.02em}}
.date{{font-size:30px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;opacity:.85;position:relative}}
.foot{{bottom:{foot_bottom}px;opacity:1;color:#fff}}
</style></head><body><div class='s navy hatch'>{logo(True)}
<div style='margin-top:{top}px'>
<div class='kick'>Heri ya Siku ya Uhuru</div><div class='rule'></div>
<div class='big65'>65</div>
<h1 style='font-size:{title}px;margin-top:20px'>Miaka 65 ya <em>Uhuru</em><br>wa Tanganyika</h1>
<p class='date' style='margin-top:40px'>9 Desemba 1961 — 9 Desemba 2026</p>
<p class='lead' style='margin-top:36px;font-size:{lead}px'>Tunaadhimisha uhuru, umoja na kazi iliyojenga taifa letu.<br><span style='opacity:.75'>Happy 65th Independence Day, Tanzania.</span></p>
</div>
{stripe(150 if h < 1500 else 190)}
<div class='foot'><span>@apextaxtanzania</span><span>Apex Tax &amp; Advisory</span></div>
</div></body></html>"""

feed = poster(1080, 1350, 90, 330, 96, 36, 58)
story = poster(1080, 1920, 260, 420, 112, 40, 72)

if __name__ == "__main__":
    import asyncio
    from PIL import Image
    out = "/home/claude/apex-social/posts"
    asyncio.run(_shots([(feed, f"{out}/uhuru65_1.png")], 1080, 1350))
    asyncio.run(_shots([(story, f"{out}/uhuru65_story.png")], 1080, 1920))
    for n in ["uhuru65_1", "uhuru65_story"]:
        Image.open(f"{out}/{n}.png").convert("RGB").save(f"{out}/{n}.jpg", quality=92); os.remove(f"{out}/{n}.png")
    a = Image.open(f"{out}/uhuru65_1.jpg").resize((432, 540)); b = Image.open(f"{out}/uhuru65_story.jpg").resize((304, 540))
    s = Image.new("RGB", (756, 540), "white"); s.paste(a, (0, 0)); s.paste(b, (452, 0)); s.save("/home/claude/work/uhuru_check.png")
