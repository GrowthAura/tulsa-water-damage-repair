import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

HOME_H2 = {"Is This What You’re Seeing?","Why Choose Tulsa Water Damage Repair for Your Wood Floor","Cupped, Buckled and Crowned Hardwood Floor Repair","Wood Floor Water Damage Services in Tulsa","Can Water Damaged Hardwood Floors Be Saved?","Is Your Floor Solid or Engineered? How to Check","When Do Water Damaged Floor Boards Need Replacing?","Wood Floors in Older Tulsa Homes and Newer Suburbs","Our Hardwood Floor Drying Process","How Long Does It Take to Dry a Water Damaged Hardwood Floor?","What Does Water Damaged Floor Repair Cost in Tulsa?","Will Homeowners Insurance Cover Wood Floor Water Damage?","Areas We Serve Around Tulsa","Frequently Asked Questions","Wet Wood Floor? Get 24/7 Help in Tulsa"}
HOME_H3 = {"Cupped Hardwood Floor Repair","Buckled Wood Floor Repair","Crowned Floor Boards","Black Stains and Musty Smell in Wood Floors","Hardwood Floor Drying","Burst Pipe Water Damage Cleanup","Dishwasher, Washing Machine and Water Heater Leak Cleanup","Water Under Hardwood Floors and Subfloor Drying"}
DRY_H2 = {"Can a Wet Hardwood Floor Be Dried Without Replacing It?","How Do Floor Drying Mats Work?","How Do We Dry a Wet Wood Floor?","How Do You Know a Wood Floor Is Really Dry?","How Long Does Hardwood Floor Drying Take?","Can You Stay Home While Your Floor Dries?","Can You Turn the Drying Equipment Off at Night?","When Is Drying the Wrong Choice?","Drying Wood Floors in Tulsa Homes","Why Choose Us to Dry Your Wood Floor?","Hardwood Floor Drying Questions","Wet Floor Now? Call Today"}
DRY_H3 = {"Drying From Below"}

BURST_H2 = {"A Pipe Just Burst. What Do You Do First?","Who Cleans Up the Water After a Pipe Bursts?","Is the Ceiling Safe If the Pipe Burst in the Attic?","Is the Drywall Wet Inside the Wall?","Will Your Wood Floor Survive a Burst Pipe?","How Do We Clean Up After a Burst Pipe?","What Problems Show Up After a Burst Pipe?","What Equipment Do We Use to Dry a Home After a Burst Pipe?","How Do We Make Sure Nothing Is Left Wet?","How Long Does Drying Take After a Burst Pipe?","Why Do Pipes Burst in Tulsa Homes?","How Do You Thaw a Frozen Pipe Without Bursting It?","How Do You Keep Pipes From Freezing Tonight?","Will Insurance Pay for a Burst Pipe in Oklahoma?","Why Choose Us After a Burst Pipe?","Burst Pipe Water Damage Questions","Pipe Burst Right Now?"}
BURST_H3 = {"“The water is off, but the floor is still wet.”","“Water is dripping from a light fixture.”","“The walls look dry, but the house smells musty.”","“My cabinets are starting to swell.”","“The plumber fixed the pipe. Aren’t we done?”","“We came home and don’t know how long it ran.”"}
APP_H2 = {"What Should You Shut Off When an Appliance Leaks?","Washing Machine Flooded the Laundry Room. What Now?","Water Heater Leaking? Who Cleans Up the Damage?","Is Your Hardwood Floor Wet After a Dishwasher Leak?","Can a Refrigerator or Ice Maker Line Damage a Floor?","What Does an Appliance Leak Do in a Tulsa Home?","What Problems Do Appliance Leaks Cause?","How Do We Handle an Appliance Leak?","What Do We Use to Dry Tight Spaces?","Does Insurance Cover an Appliance Leak in Oklahoma?","Will the City of Tulsa Lower Your Water Bill After a Leak?","How Do You Stop the Next Appliance Leak?","Why Call Us for an Appliance Leak?","Appliance Leak Questions","Appliance Leaking Right Now?"}
APP_H3 = {"“It was only a small puddle.”","“The washer drained onto the floor. Is that dirty water?”","“My cabinet floor is sagging under the sink.”","“The water heater is in the garage, but the hallway is wet.”","“The appliance is fixed, but the room still smells.”"}
AREA_H2 = {"Water Damage in Tulsa: Is Your Floor an Original?","Water Damage in Owasso: Is Your Floor on a Slab?","Water Damage in Bixby: Did It Come From Inside or Outside?","Water Damage in Broken Arrow: How Old Is Your Water Heater?","Water Damage in Jenks: What Is Under Your Wood?","What Do We Do in Every City?","Why Call Us From Anywhere in the Metro?","Service Area Questions","Water on the Floor Right Now?"}
OWA_H2 = {"Water Damage Restoration Services in Owasso, OK","Hardwood Floor Cupping After a Water Leak in Owasso","Should You Dry or Replace a Water Damaged Hardwood Floor?","Drying a Wood Floor on a Concrete Slab in Owasso","Hardwood Floor Drying Company in Owasso","Mistakes That Ruin a Wet Wood Floor","Burst Pipe Cleanup in Owasso","Washing Machine and Water Heater Flood Cleanup in Owasso","Sewage Backup on a Wood Floor in Owasso","Does Insurance Cover Water Damaged Floors in Owasso?","Cost of Hardwood Floor Water Damage Repair in Owasso","Water Damage Restoration Company in Owasso, OK"}
BIX_H2 = {"Water Damage Restoration Services in Bixby, OK","Can a Water Damaged Hardwood Floor Be Saved?","Hardwood Water Damage Drying in Bixby","Water Under Your Hardwood Floor: Who to Call in Bixby","Cupped or Buckled Hardwood Floor Repair in Bixby","Hardwood Floor Wet After a Dishwasher Leak","Washing Machine Flood Cleanup in Bixby","Water Heater Flood Cleanup in Bixby","Burst Pipe Cleanup in Bixby","Flood Damaged Wood Floors in Bixby","How Long Does It Take to Dry a Hardwood Floor?","Does Insurance Cover Hardwood Floor Water Damage?","Cost of Hardwood Floor Water Damage Repair in Bixby","Wood Floor Water Damage Company in Bixby, OK"}
JEN_H2 = {"Water Damage Restoration Services in Jenks, OK","Wood Floor Lifting, Cupping or Sounding Hollow?","Can Your Engineered Wood Floor Be Dried, or Does It Need Replacing?","The Plumber Fixed the Leak. Who Dries the Floor?","Told to Replace the Whole Floor? Get a Moisture Reading First","Ice Maker, Washer and Water Heater Leaks on Wood Floors","What You Get When We Test Your Floor","Why Waiting Costs You the Floor","Insurance and Cost of Floor Water Damage Repair","Wet Wood Floor in Jenks? Call (918) 395-9320"}
BA_H2 = {"Water Damage Restoration Services in Broken Arrow, OK","Water Heater Leak on a Hardwood Floor in Broken Arrow","Polybutylene Pipe Leaks in Older Broken Arrow Homes","Water Under Hardwood Floor: Signs to Check","Can a Water Damaged Hardwood Floor Be Refinished?","Hardwood Floor Drying Process in Broken Arrow","Washing Machine and Dishwasher Flood Cleanup in Broken Arrow","Does Insurance Cover Water Damaged Hardwood Floors?","Cost of Water Damaged Floor Repair in Broken Arrow","Hardwood Floor Water Damage Company in Broken Arrow"}
BLOG_H2 = {"Why Is My Hardwood Floor Cupping?","Why Is My Wood Floor Buckling, Lifting or Separating?","What Do Black Stains, White Haze or a Musty Smell on Wood Floors Mean?","Water Under Hardwood Floor: Where Is It Coming From?","Flood, Sewage and Crawl Space Water Damage","Can a Water Damaged Hardwood Floor Be Dried or Does It Need Replacing?","Will Insurance Pay, What Does It Cost and Who Do You Call?","Wet Wood Floor? Call Before It Gets Worse"}
CON_H2 = {"What Should You Tell Us When You Call?","What Should You Do While You Wait?","Request a Water Damage Callback","What Happens After You Call?","Where Do We Work?"}
ABOUT_H2 = {"Why Do We Put Wood Floors First?","What Services Do We Provide?","How Do We Work in Your Home?","Which Areas Do We Serve?","Have a Wet Floor Now?"}

def parse_blog(path, h1, h2s):
    lines = (ROOT/path).read_text(encoding='utf-8').splitlines()
    lines = [l.rstrip() for l in lines[lines.index(h1):] if l.strip()!='']
    blocks=[{"type":"h1","text":lines[0]}]; i=1
    while i < len(lines):
        line=lines[i]
        if line in h2s:
            blocks.append({"type":"h2","text":line}); i+=1
            items=[]
            while i < len(lines) and re.match(r'^\d+\.\s+', lines[i]):
                m=re.match(r'^(\d+)\.\s+(.*)$', lines[i])
                items.append({"n":int(m.group(1)),"q":m.group(2),"a":lines[i+1]}); i+=2
            if items: blocks.append({"type":"problems","items":items})
            continue
        blocks.append({"type":"p","text":line}); i+=1
    return blocks

def parse(path, h1, h2s, h3s, faq_heading, final_heading):
    lines = (ROOT/path).read_text(encoding='utf-8').splitlines()
    start = lines.index(h1)
    lines = [l.rstrip() for l in lines[start:] if l.strip()!='']
    blocks=[]; i=0; in_faq=False
    while i < len(lines):
        line=lines[i]
        if line==faq_heading:
            blocks.append({"type":"h2","text":line}); in_faq=True; i+=1
            items=[]
            while i < len(lines) and lines[i]!=final_heading:
                q=lines[i]; a=lines[i+1]; items.append({"q":q,"a":a}); i+=2
            blocks.append({"type":"faq","items":items}); continue
        if '\t' in line:
            rows=[]
            while i < len(lines) and '\t' in lines[i]:
                rows.append(lines[i].split('\t')); i+=1
            blocks.append({"type":"table","head":rows[0],"rows":rows[1:]}); continue
        if line.startswith('• '):
            items=[]
            while i < len(lines) and lines[i].startswith('• '):
                items.append(lines[i][2:]); i+=1
            blocks.append({"type":"ul","items":items}); continue
        if re.match(r'^\d+\.\s+', line):
            items=[]
            while i < len(lines) and re.match(r'^\d+\.\s+', lines[i]):
                items.append(re.sub(r'^\d+\.\s+','',lines[i])); i+=1
            blocks.append({"type":"ol","items":items}); continue
        if line==h1: blocks.append({"type":"h1","text":line})
        elif line in h2s: blocks.append({"type":"h2","text":line})
        elif line in h3s: blocks.append({"type":"h3","text":line})
        else: blocks.append({"type":"p","text":line})
        i+=1
    return blocks

data={
 "home": parse("content/01-homepage.md","Hardwood Floor Water Damage Repair in Tulsa, OK",HOME_H2,HOME_H3,"Frequently Asked Questions","Wet Wood Floor? Get 24/7 Help in Tulsa"),
 "drying": parse("content/02-hardwood-floor-drying.md","Wet Hardwood Floor Drying in Tulsa",DRY_H2,DRY_H3,"Hardwood Floor Drying Questions","Wet Floor Now? Call Today"),
 "burst": parse("content/03-burst-pipe.md","Burst Pipe Water Damage Cleanup in Tulsa",BURST_H2,BURST_H3,"Burst Pipe Water Damage Questions","Pipe Burst Right Now?"),
 "appliance": parse("content/04-appliance-leak.md","Appliance Leak Water Damage Cleanup in Tulsa",APP_H2,APP_H3,"Appliance Leak Questions","Appliance Leaking Right Now?"),
 "areas": parse("content/05-service-areas.md","Water Damage Service Areas Around Tulsa",AREA_H2,set(),"Service Area Questions","Water on the Floor Right Now?"),
 "owasso": parse("content/06-owasso.md","Hardwood Floor Water Damage Repair in Owasso, OK",OWA_H2,set(),None,None),
 "bixby": parse("content/07-bixby.md","Hardwood Floor Water Damage Repair in Bixby, OK",BIX_H2,set(),None,None),
 "jenks": parse("content/08-jenks.md","Hardwood Floor Water Damage Repair in Jenks, OK",JEN_H2,set(),None,None),
 "brokenarrow": parse("content/09-broken-arrow.md","Hardwood Floor Water Damage Repair in Broken Arrow, OK",BA_H2,set(),None,None),
 "blog": parse_blog("content/10-blog-problems.md","Wood Floor Water Damage: 45 Problems Homeowners Notice",BLOG_H2),
 "contact": parse("content/11-contact.md","Contact Tulsa Water Damage Repair",CON_H2,set(),None,None),
 "about": parse("content/12-about.md","About Tulsa Water Damage Repair",ABOUT_H2,set(),None,None),
}
out=ROOT/"src/data/pages.json"; out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf-8')
for k,v in data.items():
    from collections import Counter
    print(k, len(v), Counter(b['type'] for b in v), 'faq', [len(b['items']) for b in v if b['type']=='faq'], 'tables', [(len(b['rows']),len(b['head'])) for b in v if b['type']=='table'])
