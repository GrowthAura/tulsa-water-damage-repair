import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.tulsawaterdamagerepair.com"
BIZ = SITE + "/#business"
WEB = SITE + "/#website"
CITIES = ["Tulsa", "Owasso", "Bixby", "Broken Arrow", "Jenks"]
def city(name):
    return {"@type": "City", "name": name, "containedInPlace": {"@type": "State", "name": "Oklahoma"}}
CATALOG = [
    ("Hardwood Floor Water Damage Repair", "/"),
    ("Wet Hardwood Floor Drying", "/hardwood-floor-drying"),
    ("Burst Pipe Water Damage Cleanup", "/burst-pipe-water-damage"),
    ("Appliance Leak Water Damage Cleanup", "/appliance-leak-water-damage"),
    ("Hardwood Floor Water Damage Repair in Owasso", "/owasso"),
    ("Hardwood Floor Water Damage Repair in Bixby", "/bixby"),
    ("Hardwood Floor Water Damage Repair in Jenks", "/jenks"),
    ("Hardwood Floor Water Damage Repair in Broken Arrow", "/broken-arrow"),
]
def business():
    return {
        "@type": "HomeAndConstructionBusiness",
        "@id": BIZ,
        "name": "Tulsa Water Damage Repair",
        "url": SITE + "/",
        "telephone": "+1-918-395-9320",
        "logo": {"@type": "ImageObject", "@id": SITE + "/#logo", "url": SITE + "/favicon.svg", "contentUrl": SITE + "/favicon.svg"},
        "image": {"@type": "ImageObject", "@id": SITE + "/#business-image", "url": SITE + "/images/branded-van.jpg", "contentUrl": SITE + "/images/branded-van.jpg"},
        "address": {"@type": "PostalAddress", "streetAddress": "400 S 129th E Ave", "addressLocality": "Tulsa", "addressRegion": "OK", "postalCode": "74108", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 36.155058, "longitude": -95.833388},
        "hasMap": "https://www.google.com/maps/search/?api=1&query=400+S+129th+E+Ave%2C+Tulsa%2C+OK+74108",
        "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
            "opens": "00:00", "closes": "23:59"},
        "contactPoint": [
            {"@type": "ContactPoint", "telephone": "+1-918-395-9320", "contactType": "customer service",
             "areaServed": "US-OK", "availableLanguage": "en"},
            {"@type": "ContactPoint", "telephone": "+1-918-395-9320", "contactType": "emergency",
             "areaServed": "US-OK", "availableLanguage": "en"},
        ],
        "areaServed": [city(c) for c in CITIES],
        "knowsAbout": ["Hardwood floor water damage repair", "Wood floor drying", "Subfloor moisture testing",
                       "Water extraction", "Burst pipe water cleanup", "Appliance leak cleanup"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Water damage services",
            "itemListElement": [{"@type": "Offer", "url": SITE + path,
                "itemOffered": {"@type": "Service", "name": name, "url": SITE + path,
                                "provider": {"@id": BIZ}}} for name, path in CATALOG]},
    }
def website():
    return {"@type": "WebSite", "@id": WEB, "url": SITE + "/", "name": "Tulsa Water Damage Repair",
            "inLanguage": "en-US", "publisher": {"@id": BIZ}}

PAGES = {
 "index.astro": ("home", None), "hardwood-floor-drying.astro": ("service", None),
 "burst-pipe-water-damage.astro": ("service", None), "appliance-leak-water-damage.astro": ("service", None),
 "service-areas.astro": ("areas", None), "owasso.astro": ("city", "Owasso"), "bixby.astro": ("city", "Bixby"),
 "jenks.astro": ("city", "Jenks"), "broken-arrow.astro": ("city", "Broken Arrow"),
 "blog/wood-floor-water-damage-problems.astro": ("blog", None),
 "contact.astro": ("contact", None), "about-us.astro": ("about", None),
}

def extract_schema(text):
    start = text.index("const schema = [") + len("const schema = ")
    depth = 0; i = start; instr = False; esc = False
    while i < len(text):
        ch = text[i]
        if instr:
            if esc: esc = False
            elif ch == "\\": esc = True
            elif ch == '"': instr = False
        else:
            if ch == '"': instr = True
            elif ch in "[{": depth += 1
            elif ch in "]}":
                depth -= 1
                if depth == 0: break
        i += 1
    return json.loads(text[start:i+1]), start, i + 1

for rel, (kind, cityname) in PAGES.items():
    path = ROOT / "src/pages" / rel
    text = path.read_text(encoding="utf-8")
    old, s, e = extract_schema(text)
    flat = []
    for item in old:
        flat += item["@graph"] if "@graph" in item else [item]
    title = re.search(r'title="([^"]+)"', text).group(1).replace("&amp;", "&")
    desc = re.search(r'description="([^"]+)"', text).group(1)
    canon = re.search(r'canonical="([^"]+)"', text).group(1)
    og = re.search(r'ogImage="([^"]+)"', text)
    og = og.group(1) if og else "/images/branded-van.jpg"
    h1 = re.search(r'"text":\s*"([^"]+)"', (ROOT / "src/data/pages.json").read_text())  # unused guard
    svc_old = next((x for x in flat if x.get("@type") == "Service"), None)
    faq_old = next((x for x in flat if x.get("@type") == "FAQPage"), None)
    graph = [business(), website()]
    img_id = canon + "#primaryimage"
    graph.append({"@type": "ImageObject", "@id": img_id, "url": SITE + og, "contentUrl": SITE + og})
    # breadcrumb
    crumbs = None
    if kind == "city":
        crumbs = [("Home", SITE + "/"), ("Service Areas", SITE + "/service-areas"), (cityname, canon)]
    elif kind in ("service", "areas", "blog", "contact", "about"):
        label = {"areas": "Service Areas", "blog": "Wood Floor Water Damage Problems",
                 "contact": "Contact", "about": "About Us"}.get(kind, svc_old["name"] if svc_old else title)
        crumbs = [("Home", SITE + "/"), (label, canon)]
    webpage = {
        "@type": {"contact": "ContactPage", "about": "AboutPage"}.get(kind, "WebPage"),
        "@id": canon + "#webpage", "url": canon, "name": title, "description": desc,
        "inLanguage": "en-US", "isPartOf": {"@id": WEB}, "about": {"@id": BIZ},
        "primaryImageOfPage": {"@id": img_id}, "dateModified": "2026-12-23",
        "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".hero-intro"]},
    }
    if crumbs:
        webpage["breadcrumb"] = {"@id": canon + "#breadcrumb"}
    graph.append(webpage)
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "@id": canon + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(crumbs)]})
    if svc_old and kind in ("home", "service", "areas", "city"):
        svc = {"@type": "Service", "@id": canon + "#service", "name": svc_old["name"],
               "url": canon, "provider": {"@id": BIZ},
               "areaServed": [city(cityname)] if kind == "city" else [city(c) for c in CITIES],
               "mainEntityOfPage": {"@id": canon + "#webpage"}}
        if svc_old.get("serviceType"): svc["serviceType"] = svc_old["serviceType"]
        if svc_old.get("description"): svc["description"] = svc_old["description"]
        svc["offers"] = {"@type": "Offer", "url": canon, "itemOffered": {"@id": canon + "#service"}}
        graph.append(svc)
        webpage["about"] = {"@id": canon + "#service"}
    if kind == "blog":
        graph.append({"@type": "BlogPosting", "@id": canon + "#article",
            "headline": "Wood Floor Water Damage: 45 Problems Homeowners Notice",
            "description": desc, "url": canon, "inLanguage": "en-US",
            "datePublished": "2026-12-23", "dateModified": "2026-12-23",
            "author": {"@id": BIZ}, "publisher": {"@id": BIZ},
            "image": {"@id": img_id}, "mainEntityOfPage": {"@id": canon + "#webpage"}})
    if kind == "about":
        webpage["mainEntity"] = {"@id": BIZ}
    if kind == "contact":
        webpage["about"] = {"@id": BIZ}
    if faq_old:
        graph.append({"@type": "FAQPage", "@id": canon + "#faq", "url": canon,
                      "isPartOf": {"@id": canon + "#webpage"}, "mainEntity": faq_old["mainEntity"]})
    new_schema = [{"@context": "https://schema.org", "@graph": graph}]
    text = text[:s] + json.dumps(new_schema, indent=2, ensure_ascii=False) + text[e:]
    path.write_text(text, encoding="utf-8")
    print(rel, kind, "entities", len(graph), [g["@type"] for g in graph])
print("done")
