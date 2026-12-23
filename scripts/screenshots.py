import threading, http.server, functools, pathlib, json, shutil
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent
OUT=ROOT/"qa/screenshots"; OUT.mkdir(parents=True,exist_ok=True)
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT/"dist"))
srv=http.server.ThreadingHTTPServer(("127.0.0.1",8932),handler)
threading.Thread(target=srv.serve_forever,daemon=True).start()
pages=[("homepage","/index.html"),("drying","/hardwood-floor-drying.html"),("burst","/burst-pipe-water-damage.html"),("appliance","/appliance-leak-water-damage.html"),("service-areas","/service-areas.html"),("owasso","/owasso.html"),("bixby","/bixby.html"),("jenks","/jenks.html"),("broken-arrow","/broken-arrow.html"),("blog","/blog/wood-floor-water-damage-problems.html"),("contact","/contact.html"),("about","/about-us.html")]
results={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome')
    for name,path in pages:
        for label,w,h in [("desktop",1440,1000),("mobile",390,844)]:
            pg=b.new_page(viewport={"width":w,"height":h})
            pg.goto(f"http://127.0.0.1:8932{path}",wait_until="networkidle")
            pg.wait_for_timeout(700)
            metrics=pg.evaluate("""() => {
              const cs=(sel)=>{const e=document.querySelector(sel); if(!e) return null; const s=getComputedStyle(e); return s.fontSize;};
              const mc=document.querySelector('.mobile-call'); const r=mc?mc.getBoundingClientRect():null;
              const nav=document.querySelector('.main-nav'); const brand=document.querySelector('.brand');
              return {scrollWidth:document.documentElement.scrollWidth, h1:cs('h1'), h2:cs('main h2'), h3:cs('main h3'), body:cs('body'),
                heroBg:getComputedStyle(document.querySelector('.hero')).backgroundImage.slice(0,60),
                headerBg:getComputedStyle(document.querySelector('.site-header')).backgroundColor,
                footerBg:getComputedStyle(document.querySelector('.site-footer')).backgroundImage.slice(0,60),
                mobileCall: mc?{display:getComputedStyle(mc).display,bottom:Math.round(innerHeight-r.bottom),text:mc.innerText}:null,
                breadcrumb:document.querySelector('.breadcrumb')?.innerText||null,
                form:!!document.querySelector('.callback-form')};
            }""")
            pg.screenshot(path=str(OUT/f"{name}-{label}-top.png"))
            pg.evaluate("""async () => { for (let y=0; y<document.body.scrollHeight; y+=700) { window.scrollTo(0,y); await new Promise(r=>setTimeout(r,160)); } window.scrollTo(0,0); }""")
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(OUT/f"{name}-{label}-full.png"),full_page=True)
            results[f"{name}-{label}"]={"title":pg.title(),"viewport":w,**metrics}
            pg.close()
    b.close()
srv.shutdown()
yf=pathlib.Path.home()/"workspace/your_files"; yf.mkdir(exist_ok=True)
for name,_ in pages:
    for label in ("desktop","mobile"):
        shutil.copy(OUT/f"{name}-{label}-top.png", yf/f"tulsa-new-{name}-{label}.png")
print(json.dumps(results,indent=1))
