"""Append a 2.5 s reply/WhatsApp CTA end card to client trip videos.
Usage: python3 stories/tool/make_client_cta.py clients/stories/<name>_story.mp4 ...  -> stories/clients_cta/<name>_cta.mp4"""
import base64, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright
REPO = pathlib.Path(__file__).resolve().parents[2]; TOOL = REPO / 'stories/tool'; OUT = REPO / 'stories/clients_cta'; OUT.mkdir(exist_ok=True)
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
FONTS = ''.join(f"@font-face{{font-family:Cairo;font-weight:{w};src:url(data:font/woff2;base64,{b64(TOOL/f'fonts/cairo-{s}-{w}-normal.woff2')}) format('woff2');{r}}}" for w in (700, 900) for s, r in (('arabic', ''), ('latin', 'unicode-range:U+0000-00FF;')))
card = OUT / '_endcard.png'
HTML = f"""<html><head><style>{FONTS}*{{margin:0;padding:0}}body{{width:1080px;height:1920px;font-family:Cairo;direction:rtl;overflow:hidden;
background:radial-gradient(circle at 50% 35%,#1D4FA8 0%,#0B2A6B 55%,#061636 100%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px;text-align:center}}</style></head><body>
<div style="font-size:150px">🤩</div>
<div style="font-weight:900;font-size:96px;line-height:1.3;color:#fff">عجباتك الأجواء؟</div>
<div style="font-weight:900;font-size:60px;color:#fff;background:#E53935;border-radius:26px;padding:8px 44px 20px">جاوبنا على الستوري 👇</div>
<div style="font-weight:700;font-size:50px;color:#FFD54A">ولا صيفط لينا فالواتساب</div>
<div style="font-weight:900;font-size:80px;color:#fff;background:#1FAF55;border:6px solid #fff;border-radius:999px;padding:6px 50px 18px;direction:ltr">060 905 06 21</div>
<div style="font-weight:700;font-size:36px;color:#fff;opacity:.85;direction:ltr;margin-top:40px">Redam Travel Agency</div></body></html>"""
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={'width': 1080, 'height': 1920}); pg.set_content(HTML); pg.wait_for_timeout(300); pg.screenshot(path=str(card)); br.close()
for src in sys.argv[1:]:
    src = REPO / src; out = OUT / (src.stem.replace('_story', '') + '_cta.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-loop', '1', '-t', '2.5', '-i', str(card), '-f', 'lavfi', '-t', '2.5', '-i', 'anullsrc=r=44100:cl=stereo',
        '-filter_complex', '[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[b];[0:a]aresample=44100,aformat=channel_layouts=stereo[x];[a][x][b][2:a]concat=n=2:v=1:a=1[v][au]',
        '-map', '[v]', '-map', '[au]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(out)], check=True)
    print(out.relative_to(REPO))
card.unlink()
