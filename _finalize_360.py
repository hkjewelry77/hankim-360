# -*- coding: utf-8 -*-
import os, glob
OUT = r"D:\한김주얼리\hankim-360"
BASE_URL = "https://hkjewelry77.github.io/hankim-360"
labels = {"ring-01":"반지 01","ring-02":"반지 02","ring-03":"반지 03","ring-04":"반지 04",
          "brac-01":"팔찌 01","brac-02":"팔찌 02","brac-03":"팔찌 03","brac-04":"팔찌 04"}
cards=[]
for slug in sorted(os.listdir(os.path.join(OUT,"r"))):
    d=os.path.join(OUT,"r",slug)
    if not os.path.isdir(d): continue
    # thumbnail: largest single-tile full-product frame (size 152 base), fallbacks down
    thumb=""
    for cand in ("a_0_0_152_0_0.jpg","a_0_0_114_0_0.jpg","a_0_0_76_0_0.jpg","a_0_0_19_0_0.jpg"):
        p=os.path.join(d,"images",cand)
        if os.path.exists(p): thumb="r/"+slug+"/images/"+cand; break
    if not thumb:
        imgs=sorted(glob.glob(os.path.join(d,"images","*.jpg")))
        thumb=os.path.relpath(imgs[0],OUT).replace("\\","/") if imgs else ""
    cards.append((slug,labels.get(slug,slug),thumb))

card_html="\n".join(
 f'    <a class="card" href="r/{s}/" target="_blank" rel="noopener">\n'
 f'      <div class="thumb" style="background-image:url({t})"></div>\n'
 f'      <div class="cap"><span class="spin">360&deg;</span>{l}</div>\n'
 f'    </a>' for s,l,t in cards)

INDEX = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>HK Jewelry - 360 View</title>
<style>
 :root{--bg:#f7f3ee;--ink:#1a1a1a;--gold:#b08d57;--line:#e6ddd1}
 *{box-sizing:border-box}
 body{margin:0;background:var(--bg);color:var(--ink);font-family:'Apple SD Gothic Neo','Malgun Gothic',sans-serif}
 header{text-align:center;padding:56px 20px 8px}
 header img{width:180px;max-width:60%;opacity:.9}
 header p{color:var(--gold);letter-spacing:.35em;font-size:12px;margin:14px 0 0}
 .grid{max-width:1080px;margin:0 auto;padding:32px 20px 72px;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:22px}
 .card{display:block;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;transition:transform .18s,box-shadow .18s}
 .card:hover{transform:translateY(-4px);box-shadow:0 12px 30px rgba(0,0,0,.10)}
 .thumb{aspect-ratio:1/1;background-size:contain;background-repeat:no-repeat;background-position:center;background-color:#fff}
 .cap{padding:14px 16px;font-size:15px;display:flex;align-items:center;gap:8px}
 .spin{font-size:11px;font-weight:700;color:#fff;background:var(--gold);border-radius:20px;padding:3px 9px;letter-spacing:.05em}
 footer{text-align:center;color:#9a8f80;font-size:12px;padding:0 0 48px;letter-spacing:.1em}
</style></head><body>
 <header><img src="assets/logo.png" alt="HK Jewelry"><p>INTERACTIVE 360 VIEW</p></header>
 <main class="grid">
__CARDS__
 </main>
 <footer>&copy; HK Jewelry &middot; 한김주얼리</footer>
</body></html>"""
with open(os.path.join(OUT,"index.html"),"w",encoding="utf-8") as f:
    f.write(INDEX.replace("__CARDS__",card_html))

# embed snippets
blocks=[]
for s,l,t in cards:
    url=f"{BASE_URL}/r/{s}/"
    iframe=(f'<iframe src="{url}" width="100%" height="520" loading="lazy" '
            f'style="border:0;max-width:640px;aspect-ratio:1/1" '
            f'title="HK Jewelry 360 {l}"></iframe>')
    blocks.append(f"<h3>{l}</h3>\n<p>{url}</p>\n<textarea readonly rows='4'>{iframe}</textarea>")
SNIP=("<!DOCTYPE html><html lang=ko><head><meta charset=utf-8><title>임베드 코드</title>"
 "<style>body{font-family:sans-serif;max-width:820px;margin:40px auto;padding:0 16px;line-height:1.5}"
 "textarea{width:100%;font-family:monospace;font-size:12px;padding:8px;box-sizing:border-box}h3{margin-top:26px}</style>"
 "</head><body><h1>상품페이지 삽입 코드</h1>"
 "<p>아래 iframe 한 줄을 카페24 등 상품 상세 HTML에 붙여넣으면 360 뷰어가 그대로 박힙니다.</p>"
 + "\n".join(blocks) + "</body></html>")
with open(os.path.join(OUT,"embed_snippets.html"),"w",encoding="utf-8") as f: f.write(SNIP)

open(os.path.join(OUT,".nojekyll"),"w").close()
README=("# hankim-360\n\n한김주얼리 인터랙티브 360 뷰어 정적 호스팅.\n\n"
 "- index.html : 전체 갤러리 랜딩\n- r/<slug>/ : 제품별 360 뷰어 (Orbitvu HTML5, 자체완결)\n"
 "- assets/logo.png : 우하단 브랜딩 로고 오버레이\n- embed_snippets.html : 상품페이지 iframe 삽입 코드\n\n"
 f"GitHub Pages: {BASE_URL}/\n")
with open(os.path.join(OUT,"README.md"),"w",encoding="utf-8") as f: f.write(README)

tot=nfile=0
for root,_,fs in os.walk(OUT):
    for fn in fs:
        p=os.path.join(root,fn); tot+=os.path.getsize(p); nfile+=1
print("FINALIZE OK  viewers:",len(cards)," files:",nfile," size_MB: %.1f"%(tot/1024/1024))
