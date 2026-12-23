import json, re, pathlib
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parent.parent
class MainText(HTMLParser):
    def __init__(self):
        super().__init__(); self.in_main=False; self.skip=0; self.skip_tags=[]; self.parts=[]; self.links=[]; self.h1=[]; self.in_h1=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='main': self.in_main=True
        if self.in_main and tag=='a': self.links.append(a.get('href',''))
        if self.in_main and (tag=='script' or 'call-btn' in a.get('class','') or 'breadcrumb' in a.get('class','') or 'callback-form' in a.get('class','') or 'form-sent' in a.get('class','')):
            self.skip+=1; self.skip_tags.append(tag)
        if self.in_main and tag=='h1': self.in_h1=True
        if self.in_main and tag in ('p','h1','h2','h3','li','td','th','tr','article','section','figure'): self.parts.append('\n')
    def handle_endtag(self,tag):
        if tag=='main': self.in_main=False
        if tag=='h1': self.in_h1=False
        if self.skip_tags and tag==self.skip_tags[-1]: self.skip_tags.pop(); self.skip-=1
    def handle_data(self,d):
        if self.in_main and self.skip==0:
            self.parts.append(d)
            if self.in_h1: self.h1.append(d)
def words(s):
    s=re.sub(r'\s*\[/[^\]]*\]','',s); s=s.replace('•',' ')
    s=re.sub(r'(?m)^\d+\.\s+','',s)
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’°%/-]*", s)
def paste_words(path,h1):
    lines=(ROOT/path).read_text(encoding='utf-8').splitlines()
    return words('\n'.join(lines[lines.index(h1):]))
BUILT={"/","/hardwood-floor-drying","/burst-pipe-water-damage","/appliance-leak-water-damage","/service-areas","/owasso","/bixby","/jenks","/broken-arrow","/blog/wood-floor-water-damage-problems","/contact","/about-us"}
PAGES=[
 ("home","dist/index.html","content/01-homepage.md","Hardwood Floor Water Damage Repair in Tulsa, OK","Hardwood Floor Water Damage Repair Tulsa, OK | 24/7","Cupped or buckled wood floor? 24/7 hardwood floor water damage repair and drying in Tulsa, Owasso, Bixby, Broken Arrow and Jenks. Call (918) 395-9320.","https://www.tulsawaterdamagerepair.com/",6),
 ("drying","dist/hardwood-floor-drying.html","content/02-hardwood-floor-drying.md","Wet Hardwood Floor Drying in Tulsa","Wet Hardwood Floor Drying in Tulsa, OK | 24/7","Wet hardwood floor in Tulsa? Drying with floor mats and daily moisture readings. See which boards can be saved. Call (918) 395-9320, 24/7.","https://www.tulsawaterdamagerepair.com/hardwood-floor-drying",7),
 ("burst","dist/burst-pipe-water-damage.html","content/03-burst-pipe.md","Burst Pipe Water Damage Cleanup in Tulsa","Burst Pipe Water Damage Cleanup in Tulsa, OK | 24/7","Pipe burst in Tulsa? Shut off the water, then call (918) 395-9320. 24/7 water removal and drying for floors, walls and ceilings, with photos for your insurer.","https://www.tulsawaterdamagerepair.com/burst-pipe-water-damage",5),
 ("appliance","dist/appliance-leak-water-damage.html","content/04-appliance-leak.md","Appliance Leak Water Damage Cleanup in Tulsa","Washer &amp; Water Heater Flood Cleanup in Tulsa, OK | 24/7","Washer, water heater or dishwasher leaked in Tulsa? 24/7 water removal and drying for floors, cabinets and walls. Call (918) 395-9320.","https://www.tulsawaterdamagerepair.com/appliance-leak-water-damage",5),
 ("areas","dist/service-areas.html","content/05-service-areas.md","Water Damage Service Areas Around Tulsa","Water Damage Service Areas: Tulsa, Owasso, Bixby &amp; More | 24/7","Water damage in Tulsa, Owasso, Bixby, Broken Arrow or Jenks? Water extraction and floor drying. Call (918) 395-9320, 24/7.","https://www.tulsawaterdamagerepair.com/service-areas",3),
 ("owasso","dist/owasso.html","content/06-owasso.md","Hardwood Floor Water Damage Repair in Owasso, OK","Hardwood Floor Water Damage Repair in Owasso, OK | 24/7","Water damaged hardwood floor in Owasso? We check the slab and subfloor, then tell you if it can be saved. 24/7: (918) 395-9320.","https://www.tulsawaterdamagerepair.com/owasso",0),
 ("bixby","dist/bixby.html","content/07-bixby.md","Hardwood Floor Water Damage Repair in Bixby, OK","Hardwood Floor Water Damage Repair Bixby, OK | 24/7 Drying","Wet or cupped wood floor in Bixby? Water extraction, moisture testing and drying to save your hardwood. Call 24/7: (918) 395-9320.","https://www.tulsawaterdamagerepair.com/bixby",0),
 ("jenks","dist/jenks.html","content/08-jenks.md","Hardwood Floor Water Damage Repair in Jenks, OK","Engineered &amp; Hardwood Floor Water Damage Repair Jenks, OK","Wood floor lifting after a leak in Jenks? Get it moisture tested before anyone tears it out. Extraction and drying, 24/7: (918) 395-9320.","https://www.tulsawaterdamagerepair.com/jenks",0),
 ("brokenarrow","dist/broken-arrow.html","content/09-broken-arrow.md","Hardwood Floor Water Damage Repair in Broken Arrow, OK","Hardwood Floor Water Damage Repair Broken Arrow, OK | 24/7","Wood floor wet from a pipe or water heater leak in Broken Arrow? Water extraction and hardwood drying. Call 24/7: (918) 395-9320.","https://www.tulsawaterdamagerepair.com/broken-arrow",0),
 ("blog","dist/blog/wood-floor-water-damage-problems.html","content/10-blog-problems.md","Wood Floor Water Damage: 45 Problems Homeowners Notice","Wood Floor Water Damage Problems: Cupping, Leaks, Drying | Tulsa","Cupped walnut floor? Backed up condensate line? Wet boards by the dishwasher? What each wood floor water problem means and what to do. (918) 395-9320.","https://www.tulsawaterdamagerepair.com/blog/wood-floor-water-damage-problems",0),
 ("contact","dist/contact.html","content/11-contact.md","Contact Tulsa Water Damage Repair","Contact Tulsa Water Damage Repair | (918) 395-9320, 24/7","Wet floor or burst pipe in Tulsa? Call (918) 395-9320, 24/7. Tell us what leaked, when and which rooms are wet. Owasso, Bixby, Broken Arrow and Jenks too.","https://www.tulsawaterdamagerepair.com/contact",0),
 ("about","dist/about-us.html","content/12-about.md","About Tulsa Water Damage Repair","About Tulsa Water Damage Repair | Wood Floor Drying Company","A Tulsa water damage company that puts wood floors first: moisture readings you can see, a written plan you approve and one contact. (918) 395-9320.","https://www.tulsawaterdamagerepair.com/about-us",0),
]
fails=[]
for name,dist,paste,h1,title,desc,canon,nfaq in PAGES:
    html=(ROOT/dist).read_text(encoding='utf-8')
    mt=MainText(); mt.feed(html)
    got=words(' '.join(mt.parts)); want=paste_words(paste,h1)
    print(f"{name}: words got={len(got)} want={len(want)} equal={got==want}")
    if got!=want:
        for i,(a,b) in enumerate(zip(got,want)):
            if a!=b: print(" first diff at",i,"got",got[max(0,i-6):i+6],"want",want[max(0,i-6):i+6]); break
        if len(got)!=len(want): print(" len diff tail got",got[len(want)-3:len(want)+8] if len(got)>len(want) else want[len(got)-3:len(got)+8])
        fails.append(name+" word-diff")
    # annotated targets in paste must all be linked in main
    paste_txt=(ROOT/paste).read_text(encoding='utf-8')
    body=paste_txt[paste_txt.index(h1):]
    annotated=sorted(set(a for a in re.findall(r'\[(/[^\]]*)\]',body) if a!='/...'))
    missing=[a for a in annotated if a not in mt.links]
    checks={
      "title": f"<title>{title}</title>" in html,
      "meta": f'name="description" content="{desc}"' in html,
      "canonical": f'rel="canonical" href="{canon}"' in html,
      "h1": html.count("<h1")==1 and ''.join(mt.h1).strip()==h1,
      "bracket left": "[/" not in re.sub(r'<script.*?</script>','',html,flags=re.S),
      "em/en dash": ("—" not in ''.join(mt.parts) and "–" not in ''.join(mt.parts)),
      "address": "400 S 129th E Ave, Tulsa, OK 74108" in html,
      "annotated linked": not missing,
      "noindex absent": "noindex" not in html,
    }
    scripts=re.findall(r'<script type="application/ld\+json">(.*?)</script>',html,re.S)
    parsed=[json.loads(s) for s in scripts]; types=[]
    for p in parsed:
        types += [g.get('@type') for g in p['@graph']] if '@graph' in p else [p.get('@type')]
    checks["business once"]=types.count("HomeAndConstructionBusiness")==1
    graph=[g for p in parsed for g in (p['@graph'] if '@graph' in p else [p])]
    faq=[g for g in graph if g.get('@type')=='FAQPage']
    checks["faq schema count"]=(len(faq[0]['mainEntity']) if faq else 0)==nfaq
    for k,v in checks.items():
        print(f"  {k}: {v}")
        if v is False: fails.append(f"{name} {k} {missing if k=='annotated linked' else ''}")
    print("  schema types:",types,"annotated:",annotated)
    if nfaq:
        faq_items=re.findall(r'<article class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>',html,re.S)
        strip=lambda x: re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',x)).strip()
        vis=[(strip(q),strip(a)) for q,a in faq_items]
        sch=[(e['name'],e['acceptedAnswer']['text']) for e in faq[0]['mainEntity']]
        print("  faq visible=schema:",vis==sch,len(vis))
        if vis!=sch: fails.append(name+" faq visible=schema")
    all_links=re.findall(r'href="(/[^"#]*)"',html)
    broken=[l for l in set(all_links) if l not in BUILT and not l.startswith(("/images/","/fonts/","/_astro/")) and l!="/favicon.svg"]
    print("  broken internal:",broken)
    if broken: fails.append(name+" broken "+str(broken))
    selflink=canon.replace("https://www.tulsawaterdamagerepair.com","") or "/"
    # breadcrumb/header/footer excluded: mt.links is main only but includes breadcrumb links; remove breadcrumb hrefs check by excluding city pages home/areas (not self)
    body_self=selflink in mt.links
    print("  body self-link:",body_self)
    if body_self: fails.append(name+" body self-link")
    imgs=re.findall(r'<img src="([^"]+)" alt="([^"]*)"',html)
    print("  images:",imgs)
    for src,alt in imgs:
        if not alt: fails.append(name+" img alt "+src)
        f=ROOT/("dist"+src)
        if not f.exists(): fails.append(name+" img missing "+src)
        elif src.endswith('.webp') and f.stat().st_size>=200000: fails.append(name+" webp >=200KB "+src)

# --- killer schema + sitemap audit ---
import xml.etree.ElementTree as ET
for name,dist,paste,h1,title,desc,canon,nfaq in PAGES:
    html=(ROOT/dist).read_text(encoding='utf-8')
    scripts=re.findall(r'<script type="application/ld\+json">(.*?)</script>',html,re.S)
    if len(scripts)!=1: fails.append(name+" jsonld script count "+str(len(scripts)))
    graph=json.loads(scripts[0])['@graph']
    ids=[g['@id'] for g in graph if '@id' in g]
    if len(ids)!=len(set(ids)): fails.append(name+" duplicate @id")
    refs=set(re.findall(r'"@id":\s*"([^"]+)"',scripts[0]))
    # nested catalog/logo ids are defined inline; graph ids + inline ids:
    defined=set(re.findall(r'"@id":\s*"([^"]+)"',scripts[0]))
    biz=[g for g in graph if g.get('@type')=='HomeAndConstructionBusiness']
    if len(biz)!=1: fails.append(name+" business entity count")
    else:
        b=biz[0]
        for k in ['geo','hasMap','contactPoint','areaServed','knowsAbout','hasOfferCatalog','logo','image','openingHoursSpecification']:
            if k not in b: fails.append(name+" business missing "+k)
        if b.get('geo')!={"@type":"GeoCoordinates","latitude":36.155058,"longitude":-95.833388}: fails.append(name+" geo")
        if len(b.get('areaServed',[]))!=5: fails.append(name+" areaServed")
        if len(b.get('hasOfferCatalog',{}).get('itemListElement',[]))!=8: fails.append(name+" catalog")
        for bad in ['aggregateRating','review','priceRange','sameAs','foundingDate']:
            if bad in b: fails.append(name+" fake field "+bad)
    types=[g.get('@type') for g in graph]
    for need in ['WebSite','ImageObject']:
        if need not in types: fails.append(name+" missing "+need)
    if not any(x in types for x in ['WebPage','ContactPage','AboutPage']): fails.append(name+" missing webpage")
    print(name,"graph entities",len(graph),types)
for f,root_tag,count in [('dist/sitemap.xml','urlset',12),('dist/sitemap_index.xml','sitemapindex',1)]:
    txt=(ROOT/f).read_text()
    if 'xml-stylesheet type="text/xsl" href="/sitemap.xsl"' not in txt: fails.append(f+" xsl pi")
    root=ET.parse(ROOT/f).getroot()
    ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
    locs=root.findall('.//s:loc',ns); mods=root.findall('.//s:lastmod',ns)
    print(f,"locs",len(locs),"lastmods",len(mods))
    if len(locs)!=count or len(mods)!=count: fails.append(f+" count")
    for bad in ['<image:','<priority>','<changefreq>']:
        if bad in txt: fails.append(f+" banned "+bad)
ET.parse(ROOT/'dist/sitemap.xsl'); print("sitemap.xsl well-formed")
robots=(ROOT/'dist/robots.txt').read_text()
for bot in ['GPTBot','ClaudeBot','PerplexityBot','Google-Extended','sitemap_index.xml']:
    if bot not in robots: fails.append("robots missing "+bot)
css=''.join(p.read_text() for p in (ROOT/'dist/_astro').glob('*.css'))
for needle in ['callPulse','text-decoration:none']:
    if needle not in css: fails.append("css missing "+needle)
print("css callPulse + underline-none present")

print("FAILS",len(fails),fails)
