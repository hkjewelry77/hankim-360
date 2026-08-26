# -*- coding: utf-8 -*-
import os, shutil, glob

SRC  = r"D:\한김쵤영\장비컷"
OUT  = r"D:\한김주얼리\hankim-360"
LOGO = r"D:\한김주얼리\SNS프로젝트\hkj_brand_assets\logo_trim_dark.png"
BASE_URL = "https://hkjewelry77.github.io/hankim-360"

viewers = [
    ("26.07.12 반지_1","ring-01","반지 01"),
    ("26.07.12 반지_2","ring-02","반지 02"),
    ("26.07.12 반지_3","ring-03","반지 03"),
    ("26.07.12 반지_4","ring-04","반지 04"),
    ("26.07.12 팔지_1","brac-01","팔찌 01"),
    ("26.07.12 팔지_2","brac-02","팔찌 02"),
    ("26.07.12 팔지_3","brac-03","팔찌 03"),
    ("26.07.12 팔지_4","brac-04","팔찌 04"),
]

OVERLAY = ('\n<!-- HK Jewelry branding overlay -->\n'
 '<img src="../../assets/logo.png" alt="HK Jewelry" '
 'style="position:fixed;right:16px;bottom:14px;width:104px;max-width:24vw;'
 'opacity:.55;pointer-events:none;z-index:2147483000;'
 'filter:drop-shadow(0 1px 2px rgba(255,255,255,.85))">\n')

def build_viewer(src_folder, slug):
    src = os.path.join(SRC, src_folder)
    dst = os.path.join(OUT, "r", slug)
    if os.path.isdir(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst)
    htmls = [f for f in os.listdir(dst) if f.lower().endswith(".html")]
    src_html = os.path.join(dst, htmls[0])
    with open(src_html, encoding="utf-8") as f: doc = f.read()
    doc = doc.replace("</body>", OVERLAY + "</body>")
    with open(os.path.join(dst,"index.html"),"w",encoding="utf-8") as f: f.write(doc)
    if htmls[0].lower() != "index.html": os.remove(src_html)
    imgs = sorted(glob.glob(os.path.join(dst,"images","*.jpg")))
    thumb = os.path.relpath(imgs[0], OUT).replace("\\","/") if imgs else ""
    return thumb

os.makedirs(os.path.join(OUT,"assets"), exist_ok=True)
shutil.copy(LOGO, os.path.join(OUT,"assets","logo.png"))

cards=[]
for folder,slug,label in viewers:
    if not os.path.isdir(os.path.join(SRC,folder)):
        print("SKIP missing:", folder); continue
    thumb = build_viewer(folder, slug)
    cards.append((slug,label,thumb))
    print("BUILT:", slug)

# ---- gallery index.html ----
card_html = "\n".join(
 '    <a class="card" href="r/{s}/" target="_blank" rel="noopener">\n'
 '      <div class="thumb" style="background-image:url({t})"></div>\n'
 '      <div class="cap"><span class="spin">360&deg;</span>{l}</div>\n'
 '    </a>'.format(s=s,l=l,t=t) for s,l,t in cards)

index = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>HK Jewelry - 360 View</title>
<style>
 :root{--bg:#f7f3ee;--ink:#1a1a1a;--gold:#b08d57;--line:#e6ddd1}
 *{box-sizing:border-box}
 body{margin:0;background:var(--bg);color:var(--ink);
   font-family:'Apple SD Gothic Neo','Malgun Gothic',sans-serif}
 header{text-align:center;padding:56px 20px 8px}
 header img{width:180px;max-width:60%;opacity:.9}
 header p{color:var(--gold);letter-spacing:.35em;font-size:12px;margin:14px 0 0}
 .grid{max-width:1080px;margin:0 auto;padding:32px 20px 72px;
   display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:22px}
 .card{display:block;text-decoration:none;color:inherit;background:#fff;
   border:1px solid var(--line);border-radius:14px;overflow:hidden;
   transition:transform .18s,box-shadow .18s}
 .card:hover{transform:translateY(-4px);box-shadow:0 12px 30px rgba(0,0,0,.10)}
 .thumb{aspect-ratio:1/1;background-size:cover;background-position:center;background-color:#efe9e1}
 .cap{padding:14px 16px;font-size:15px;display:flex;align-items:center;gap:8px}
 .spin{font-size:11px;font-weight:700;color:#fff;background:var(--gold);
   border-radius:20px;padding:3px 9px;letter-spacing:.05em}
 footer{text-align:center;color:#9a8f80;font-size:12px;padding:0 0 48px;letter-spacing:.1em}
</style></head><body>
 <header>
   <img src="assets/logo.png" alt="HK Jewelry">
   <p>INTERACTIVE 360 VIEW</p>
 </header>
 <main class="grid">
{cards}
 </main>
 <footer>&copy; HK Jewelry &middot; 한김주얼리</footer>
</body></html>""".format(cards=card_html)

with open(os.path.join(OUT,"index.html"),"w",encoding="utf-8") as f: f.write(index)

# ---- embed snippets ----
rows = []
for s,l,t in cards:
    url = BASE_URL + "/r/" + s + "/"
    iframe = ('<iframe src="%s" width="100%%" height="520" loading="lazy" '
              'style="border:0;max-width:640px;aspect-ratio:1/1" '
              'title="HK Jewelry 360 %s"></iframe>') % (url, l)
    rows.append("<h3>%s</h3>\n<p>URL: <a href='%s'>%s</a></p>\n<textarea readonly rows='4' style='width:100%%'>%s</textarea>" % (l,url,url,iframe))
snip = ("<!DOCTYPE html><html lang=ko><head><meta charset=utf-8>"
        "<title>임베드 코드</title><style>body{font-family:sans-serif;max-width:800px;margin:40px auto;padding:0 16px}"
        "textarea{font-family:monospace;font-size:12px;padding:8px}h3{margin-top:28px}</style></head><body>"
        "<h1>상품페이지 삽입 코드</h1>"
        "<p>아래 iframe 한 줄을 카페24/상품 상세페이지 HTML에 붙여넣으면 360 뷰어가 그대로 박힙니다.</p>"
        + "\n".join(rows) + "</body></html>")
with open(os.path.join(OUT,"embed_snippets.html"),"w",encoding="utf-8") as f: f.write(snip)

# ---- .nojekyll + README ----
open(os.path.join(OUT,".nojekyll"),"w").close()
readme = ("# hankim-360\n\n한김주얼리 인터랙티브 360 뷰어 정적 호스팅.\n\n"
 "- `index.html` : 전체 갤러리 랜딩\n"
 "- `r/<slug>/` : 제품별 360 뷰어 (Orbitvu HTML5, 자체완결)\n"
 "- `assets/logo.png` : 우하단 브랜딩 로고 오버레이\n"
 "- `embed_snippets.html` : 상품페이지 iframe 삽입 코드\n\n"
 "## 새 제품 추가\n1. Orbitvu에서 360 HTML5 export\n2. `_build_360.py`의 viewers 목록에 추가\n3. `python _build_360.py` 실행 → git push\n\n"
 "GitHub Pages: %s/\n" % BASE_URL)
with open(os.path.join(OUT,"README.md"),"w",encoding="utf-8") as f: f.write(readme)

# ---- summary ----
tot=0; nfile=0
for root,_,fs in os.walk(OUT):
    for fn in fs:
        tot+=os.path.getsize(os.path.join(root,fn)); nfile+=1
print("---- BUILD DONE ----")
print("viewers:", len(cards))
print("files:", nfile)
print("size_MB: %.1f" % (tot/1024/1024))
print("out:", OUT)
