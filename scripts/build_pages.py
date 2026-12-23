import json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parent.parent
ALL=["/","/hardwood-floor-drying","/burst-pipe-water-damage","/appliance-leak-water-damage","/service-areas","/owasso","/bixby","/jenks","/broken-arrow","/blog/wood-floor-water-damage-problems","/contact","/about-us"]
BIZ={"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":"https://tulsawaterdamagerepair.com/#business","name":"Tulsa Water Damage Repair","url":"https://tulsawaterdamagerepair.com/","telephone":"+1-918-395-9320","address":{"@type":"PostalAddress","streetAddress":"400 S 129th E Ave","addressLocality":"Tulsa","addressRegion":"OK","postalCode":"74108","addressCountry":"US"},"openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"},"areaServed":["Tulsa, OK","Owasso, OK","Bixby, OK","Broken Arrow, OK","Jenks, OK"]}
def supplied_schema(content):
    txt=(ROOT/content).read_text(encoding='utf-8')
    i=txt.find('\n{\n')
    if i<0: return None
    start=i+1; depth=0
    for j in range(start,len(txt)):
        if txt[j]=='{': depth+=1
        elif txt[j]=='}':
            depth-=1
            if depth==0: return json.loads(txt[start:j+1])
    return None

PAGES=[
 dict(key="home",file="index.astro",content="content/01-homepage.md",title="Hardwood Floor Water Damage Repair Tulsa, OK | 24/7",desc="Cupped or buckled wood floor? 24/7 hardwood floor water damage repair and drying in Tulsa, Owasso, Bixby, Broken Arrow and Jenks. Call (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/",hero="/images/home-hero-moisture-meter.jpg",heroAlt="Technician taking a moisture reading on a wet hardwood floor",inserts=[
  {"afterTableIn":"Why Choose Tulsa Water Damage Repair for Your Wood Floor","src":"/images/branded-van.jpg","alt":"Tulsa Water Damage Repair branded van","wide":True},
  {"afterText":"A cupped floor has board edges higher than the centers, so it looks and feels wavy. The underside is wetter than the top. Oak, walnut and other woods can all cup. We stop the moisture source, dry the floor from above and through the seams, and track readings. Mild cupping can flatten as the wood dries. Sanding comes later, only if the boards stay uneven.","src":"/images/home-cupped-boards.jpg","alt":"Cupped hardwood boards after a water leak"},
  {"afterText":"Floor drying mats, air movers and dehumidifiers, matched to your floor and checked with a moisture meter. See hardwood floor drying in Tulsa [/hardwood-floor-drying]","src":"/images/home-drying-mats.jpg","alt":"Drying equipment on a water damaged hardwood floor"}]),
 dict(key="drying",file="hardwood-floor-drying.astro",content="content/02-hardwood-floor-drying.md",title="Wet Hardwood Floor Drying in Tulsa, OK | 24/7",desc="Wet hardwood floor in Tulsa? Drying with floor mats and daily moisture readings. See which boards can be saved. Call (918) 395-9320, 24/7.",canon="https://tulsawaterdamagerepair.com/hardwood-floor-drying",hero="/images/drying-hero-mats.jpg",heroAlt="Floor drying mats on a wet hardwood floor",inserts=[
  {"afterText":"Household fans mainly dry the surface. Water under the boards can stay there.","src":"/images/drying-air-mover-dehumidifier.jpg","alt":"Air mover and dehumidifier drying a wood floor"},
  {"afterText":"A wood floor is dry when the wet boards and subfloor read within about 2 points of an unaffected area in the same home, often 6 to 9 percent. Feeling dry to the touch is not enough, because boards can still be wet inside.","src":"/images/drying-moisture-meter.jpg","alt":"Moisture meter reading on a water damaged wood floor"}]),
 dict(key="burst",file="burst-pipe-water-damage.astro",content="content/03-burst-pipe.md",title="Burst Pipe Water Damage Cleanup in Tulsa, OK | 24/7",desc="Pipe burst in Tulsa? Shut off the water, then call (918) 395-9320. 24/7 water removal and drying for floors, walls and ceilings, with photos for your insurer.",canon="https://tulsawaterdamagerepair.com/burst-pipe-water-damage",hero="/images/burst-hero-extraction.jpg",heroAlt="Water extraction after a burst pipe",inserts=[
  {"afterText":"It can be, even when the paint looks fine. Soft spots, swelling, stains, peeling paint and a musty smell are warning signs. We check with a moisture meter, remove soaked insulation where needed, and dry the wall or cut out drywall that can’t be saved.","src":"/images/burst-wall-moisture-meter.jpg","alt":"Checking drywall moisture after a pipe burst"},
  {"afterText":"Plan on several days to two weeks. Wood floors often take 7 to 14 days. Wet insulation, thick materials and water that sat for hours add time.","src":"/images/burst-drying-equipment.jpg","alt":"Drying a home after a burst pipe"}]),
 dict(key="appliance",file="appliance-leak-water-damage.astro",content="content/04-appliance-leak.md",title="Washer & Water Heater Flood Cleanup in Tulsa, OK | 24/7",desc="Washer, water heater or dishwasher leaked in Tulsa? 24/7 water removal and drying for floors, cabinets and walls. Call (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/appliance-leak-water-damage",hero="/images/appliance-laundry-extraction.jpg",heroAlt="Washing machine flood cleanup in a laundry room",inserts=[
  {"afterText":"We do. A plumber repairs or replaces the tank, and our water heater flood cleanup deals with the water it left behind. A tank can keep draining while the supply stays on, so close that valve first. After a hot water tank leak, we check the closet, the wall behind it and every floor the water could reach.","src":"/images/appliance-water-heater.jpg","alt":"Water heater flood cleanup"},
  {"afterText":"Watch for cupped boards, dark seams or a soft spot in front of the dishwasher or sink. By then water has often travelled under the cabinets too. Boards can often be saved with hardwood floor drying [/hardwood-floor-drying]","src":"/images/appliance-dishwasher-meter.jpg","alt":"Checking a hardwood floor after a dishwasher leak"}]),
 dict(key="areas",file="service-areas.astro",content="content/05-service-areas.md",title="Water Damage Service Areas: Tulsa, Owasso, Bixby & More | 24/7",desc="Water damage in Tulsa, Owasso, Bixby, Broken Arrow or Jenks? Water extraction and floor drying. Call (918) 395-9320, 24/7.",canon="https://tulsawaterdamagerepair.com/service-areas",hero="/images/service-areas-map.jpg",heroAlt="Water damage service areas around Tulsa, Oklahoma",inserts=[]),
 dict(key="owasso",file="owasso.astro",content="content/06-owasso.md",title="Hardwood Floor Water Damage Repair in Owasso, OK | 24/7",desc="Water damaged hardwood floor in Owasso? We check the slab and subfloor, then tell you if it can be saved. 24/7: (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/owasso",hero="/images/owasso-water-damaged-hardwood-floor.webp",heroAlt="Water damaged hardwood floor in an Owasso home",city="Owasso",inserts=[
  {"afterText":"Concrete takes in water slowly and gives it back slowly. A floor can look finished while the slab is still wet, and new boards laid on it can cup all over again. That is why the slab is tested before anything goes back down.","src":"/images/owasso-floor-moisture-reading.webp","alt":"Moisture meter reading on a wet hardwood floor"},
  {"afterText":"You see the readings and approve a written plan before work starts. Where boards can stay, the work is hardwood floor drying [/hardwood-floor-drying] with mats that pull moisture up through the wood.","src":"/images/owasso-hardwood-floor-drying.webp","alt":"Hardwood floor drying with mats in Owasso, OK"}]),
 dict(key="bixby",file="bixby.astro",content="content/07-bixby.md",title="Hardwood Floor Water Damage Repair Bixby, OK | 24/7 Drying",desc="Wet or cupped wood floor in Bixby? Water extraction, moisture testing and drying to save your hardwood. Call 24/7: (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/bixby",hero="/images/bixby-hardwood-floor-moisture-check.webp",heroAlt="Checking moisture in a water damaged hardwood floor in Bixby, OK",city="Bixby",inserts=[
  {"afterText":"“We have walnut floors and we’ve noticed some cupping.” Do not sand it yet. A floor sanded while damp can crown after it dries.","src":"/images/bixby-cupped-wide-plank-floor.webp","alt":"Cupped wide plank hardwood floor in a Bixby home"},
  {"afterText":"See how hardwood floor drying [/hardwood-floor-drying] works.","src":"/images/bixby-hardwood-floor-drying-mats.webp","alt":"Hardwood floor drying mats set up in a Bixby home"}]),
 dict(key="jenks",file="jenks.astro",content="content/08-jenks.md",title="Engineered & Hardwood Floor Water Damage Repair Jenks, OK",desc="Wood floor lifting after a leak in Jenks? Get it moisture tested before anyone tears it out. Extraction and drying, 24/7: (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/jenks",hero="/images/jenks-engineered-floor-water-damage.webp",heroAlt="Water damaged engineered wood floor in a Jenks home",city="Jenks",inserts=[
  {"afterText":"Sometimes replacing it all is the right call. Sometimes the damage stops a few rows from the leak. A reading shows where the wet area ends, so you see that line before you pay for a new floor.","src":"/images/jenks-slab-floor-moisture-test.webp","alt":"Testing moisture under a wood floor on a slab in Jenks, OK"},
  {"afterText":"If the floor can stay, mats pull water out through the seams while air movers and dehumidifiers clear the room. Here is how hardwood floor drying [/hardwood-floor-drying] works.","src":"/images/jenks-kitchen-wood-floor-drying.webp","alt":"Kitchen hardwood floor drying after a water line leak in Jenks"}]),
 dict(key="brokenarrow",file="broken-arrow.astro",content="content/09-broken-arrow.md",title="Hardwood Floor Water Damage Repair Broken Arrow, OK | 24/7",desc="Wood floor wet from a pipe or water heater leak in Broken Arrow? Water extraction and hardwood drying. Call 24/7: (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/broken-arrow",hero="/images/broken-arrow-hardwood-floor-drying.webp",heroAlt="Hardwood floor drying after a water leak in a Broken Arrow home",city="Broken Arrow",inserts=[
  {"afterText":"Close the cold water valve on the tank, then call. A leaking tank sends water under baseboards and into the next room, often under the wood where you cannot see it. Tank water heaters usually last about 8 to 12 years, so an older one by your wood floor is worth checking. We extract the water and dry the floor, subfloor and lower walls.","src":"/images/broken-arrow-water-heater-leak-floor.webp","alt":"Water heater leak next to a wood floor in Broken Arrow, OK"},
  {"afterText":"Any one of these is reason to get a moisture reading. Call (918) 395-9320.","src":"/images/broken-arrow-subfloor-moisture-reading.webp","alt":"Subfloor moisture reading under hardwood in Broken Arrow"}]),
 dict(key="blog",file="blog/wood-floor-water-damage-problems.astro",content="content/10-blog-problems.md",title="Wood Floor Water Damage Problems: Cupping, Leaks, Drying | Tulsa",desc="Cupped walnut floor? Backed up condensate line? Wet boards by the dishwasher? What each wood floor water problem means and what to do. (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/blog/wood-floor-water-damage-problems",hero="/images/blog-cupped-boards.webp",heroAlt="Cupped hardwood boards after a water leak",inserts=[
  {"afterProblemsIn":"What Do Black Stains, White Haze or a Musty Smell on Wood Floors Mean?","src":"/images/blog-moisture-meter.webp","alt":"Moisture meter on a wet wood floor"},
  {"afterProblemsIn":"Can a Water Damaged Hardwood Floor Be Dried or Does It Need Replacing?","src":"/images/blog-drying-mats.webp","alt":"Drying mats on a hardwood floor"}]),
 dict(key="contact",file="contact.astro",content="content/11-contact.md",title="Contact Tulsa Water Damage Repair | (918) 395-9320, 24/7",desc="Wet floor or burst pipe in Tulsa? Call (918) 395-9320, 24/7. Tell us what leaked, when and which rooms are wet. Owasso, Bixby, Broken Arrow and Jenks too.",canon="https://tulsawaterdamagerepair.com/contact",hero=None,heroAlt=None,form=True,inserts=[]),
 dict(key="about",file="about-us.astro",content="content/12-about.md",title="About Tulsa Water Damage Repair | Wood Floor Drying Company",desc="A Tulsa water damage company that puts wood floors first: moisture readings you can see, a written plan you approve and one contact. (918) 395-9320.",canon="https://tulsawaterdamagerepair.com/about-us",hero=None,heroAlt=None,inserts=[]),
]
data=json.loads((ROOT/'src/data/pages.json').read_text())
for pg in PAGES:
    blocks=data[pg['key']]
    faq=[b for b in blocks if b['type']=='faq']
    schema=[]
    sup=supplied_schema(pg['content'])
    if sup: schema.append(sup)
    schema.append(BIZ)
    if faq:
        schema.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":f['q'],"acceptedAnswer":{"@type":"Answer","text":re.sub(r'\s*\[/[^\]]*\]','',f['a'])}} for f in faq[0]['items']]})
    rel='../' if '/' not in pg['file'] else '../../'
    crumb=''
    if pg.get('city'):
        crumb=f''' breadcrumb={{{json.dumps([{"name":"Home","href":"/"},{"name":"Service Areas","href":"/service-areas"},{"name":pg['city']}])}}}'''
    hero_props=f'heroImage={json.dumps(pg["hero"])} heroAlt={json.dumps(pg["heroAlt"])}' if pg['hero'] else ''
    og=f'  ogImage={json.dumps(pg["hero"])}\n' if pg['hero'] else ''
    form=' contactForm={true}' if pg.get('form') else ''
    out=f"""---
import Base from '{rel}layouts/Base.astro';
import PageBody from '{rel}components/PageBody.astro';
import data from '{rel}data/pages.json';
const blocks = data.{pg['key']};
const schema = {json.dumps(schema,ensure_ascii=False,indent=2)};
const inserts = {json.dumps(pg['inserts'],ensure_ascii=False,indent=2)};
---
<Base
  title={json.dumps(pg['title'],ensure_ascii=False)}
  description={json.dumps(pg['desc'],ensure_ascii=False)}
  canonical={json.dumps(pg['canon'])}
{og}  schema={{schema}}
>
  <PageBody blocks={{blocks}} active={{{json.dumps(ALL)}}} {hero_props} inserts={{inserts}}{crumb}{form} />
</Base>
"""
    dest=ROOT/'src/pages'/pg['file']; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_text(out,encoding='utf-8')
    print(pg['key'],'schema types',[ ( [g.get('@type') for g in s['@graph']] if '@graph' in s else s.get('@type')) for s in schema],'faq',len(faq[0]['items']) if faq else 0)
