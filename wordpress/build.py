import html, datetime
DARK="#15191e"; LIGHT="#f4f3ef"; ACC="#c2410c"
def esc(t): return html.escape(t, quote=False)
def h(level, text):
    return f'<!-- wp:heading {{"level":{level}}} -->\n<h{level} class="wp-block-heading">{esc(text)}</h{level}>\n<!-- /wp:heading -->'
def h2(text): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{esc(text)}</h2>\n<!-- /wp:heading -->'
def p(text, raw=False):
    t = text if raw else esc(text)
    return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
def ul(items, raw=False):
    lis="\n".join(f'<!-- wp:list-item -->\n<li>{i if raw else esc(i)}</li>\n<!-- /wp:list-item -->' for i in items)
    return f'<!-- wp:list -->\n<ul class="wp-block-list">{lis}</ul>\n<!-- /wp:list -->'
def ol(items):
    lis="\n".join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)
    return f'<!-- wp:list {{"ordered":true}} -->\n<ol class="wp-block-list">{lis}</ol>\n<!-- /wp:list -->'
def buttons(*btns):
    inner="\n".join(f'<!-- wp:button -->\n<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="{u}">{esc(t)}</a></div>\n<!-- /wp:button -->' for t,u in btns)
    return f'<!-- wp:buttons -->\n<div class="wp-block-buttons">{inner}</div>\n<!-- /wp:buttons -->'
def group(*inner):
    return '<!-- wp:group {"layout":{"type":"constrained"}} -->\n<div class="wp-block-group">' + "\n\n".join(inner) + '</div>\n<!-- /wp:group -->'
def dark(*inner):
    return ('<!-- wp:group {"style":{"color":{"background":"%s","text":"%s"},"spacing":{"padding":{"top":"64px","bottom":"64px","left":"32px","right":"32px"}}},"layout":{"type":"constrained"}} -->\n'
            '<div class="wp-block-group has-text-color has-background" style="color:%s;background-color:%s;padding-top:64px;padding-right:32px;padding-bottom:64px;padding-left:32px">' % (DARK,LIGHT,LIGHT,DARK)
            + "\n\n".join(inner) + '</div>\n<!-- /wp:group -->')
def cols(*columns):
    inner="\n".join('<!-- wp:column -->\n<div class="wp-block-column">' + "\n\n".join(c) + '</div>\n<!-- /wp:column -->' for c in columns)
    return f'<!-- wp:columns -->\n<div class="wp-block-columns">{inner}</div>\n<!-- /wp:columns -->'
def sep(): return '<!-- wp:separator -->\n<hr class="wp-block-separator has-alpha-channel-opacity"/>\n<!-- /wp:separator -->'
def photo(label): return p(f"<strong>[ADD REAL PHOTO: {esc(label)}]</strong> Replace this line with an Image block.", raw=True)

pages=[]

home = "\n\n".join([
 dark(
  p("MOLD DESIGN · INJECTION MOLDING · CNC MACHINING"),
  h(1,"Injection molds and precision CNC parts, from drawing to delivery."),
  p("We design and build plastic injection molds, mold your production parts, and machine custom precision components. One team in Chengdu handles drawing review, tooling, machining, finishing and shipment."),
  buttons(("Upload a drawing for a quote","/get-a-quote/"),("See capabilities","/capabilities/"))
 ),
 photo("mold workshop with a finished mold open on the bench"),
 cols([h(3,"2005"),p("Founded in Chengdu, Sichuan")],
      [h(3,"2,000 m²"),p("Plant in the Longquanyi Economic and Technological Development Zone")],
      [h(3,"3 workshops"),p("Mold making, injection molding and CNC machining")],
      [h(3,"One-stop"),p("From concept and drawing to mold and finished part")]),
 sep(),
 h2("What we do"),
 cols([h(3,"Mold design and making"),p("Product structure design, design-for-manufacturing review, and in-house injection mold manufacturing.")],
      [h(3,"Injection molding"),p("Production molding of plastic parts, including ABS/PC housings and waterproof, dust-proof enclosures.")],
      [h(3,"CNC precision machining"),p("Aluminum, steel and stainless steel parts for automation, fixtures and robots, with anodizing and other finishes.")]),
 buttons(("All capabilities","/capabilities/")),
 sep(),
 h2("How an order runs"),
 ol(["<strong>Send your files.</strong> 3D models and drawings, under NDA if you need one.",
     "<strong>Drawing review and quote.</strong> We check manufacturability and quote tooling and parts.",
     "<strong>Mold and machining.</strong> Weekly progress photos while your tooling is built.",
     "<strong>First samples.</strong> Measured samples shipped to you for approval.",
     "<strong>Production and delivery.</strong> Surface treatment, inspection report and shipment."]),
 sep(),
 h2("Industries we supply"),
 ul(["Automotive","Smart electronics and sensors","Cycling and sports equipment","Medical devices","Automation and robotics","Visual inspection systems","New energy tooling","Packaging machinery","Electronics assembly fixtures"]),
 dark(h2("Send a drawing. Get a review and a price."),
      p("Upload STEP, IGES or PDF drawings. We reply with a manufacturability review and quote within [X] working days."),
      buttons(("Request a quote","/get-a-quote/")))
])
pages.append(("Home","home",home))

cap = "\n\n".join([
 p("One team covers every step from concept to finished goods, so you deal with one supplier instead of three."),
 h2("Product and mold design"),
 p("Product structure design, design-for-manufacturing (DFM) review and plastic injection mold design."),
 p("[Add CAD software used, mold-flow analysis, typical design lead time]"),
 h2("Injection mold making"),
 p("Our mold workshop builds and maintains the molds that run in our own injection workshop."),
 ul(["Precision mold development and mold machining","Tooling and fixture manufacture","Mold repair and maintenance"]),
 p("[Add maximum mold size, mold steels, cavity counts, typical lead time, mold life]"),
 photo("mold workshop"),
 h2("Injection molding"),
 p("Multiple injection molding machines for batch production, from small custom runs to stable volume orders. We can also mold with customer-supplied material."),
 h(3,"Fan blades and small housings"),
 p("Precision molded fan blades, impellers and small shells, with complex structures, lightweight designs and high-toughness materials."),
 ul(["Fan components","Pump body parts","Instrument brackets","Small electronic housings"]),
 h(3,"Electronic and medical plastic housings"),
 p("ABS/PC housings molded in precision molds, including waterproof and dust-proof structures, made to your drawings."),
 ul(["Instrument housings","Sensor housings","Medical device parts","Electronic module housings"]),
 p("[Add number of machines, tonnage range, minimum order]"),
 photo("injection molding workshop"),
 h2("CNC precision machining"),
 p("Custom CNC machining of automation components, jigs and fixtures, and non-standard structural parts, from prototype samples to batch production. Four-axis machining handles complex structures."),
 h(3,"Machining operations"),
 ul(["Milling","Drilling and tapping","Precision hole positions","Chamfering and deburring","Laser marking"]),
 h(3,"Typical parts"),
 ul(["Brackets, bases and connecting plates","Flanges, flange sleeves and bushings","Inspection and assembly fixtures","Equipment parts and non-standard custom parts"]),
 h(3,"Where our parts are used"),
 ul(["Non-standard automation equipment","Jigs and fixtures, including assembly fixtures for electronics factories","Inspection instruments and visual inspection systems","Robot parts","Medical devices, new energy tooling and packaging machinery"]),
 h(3,"Materials"),
 ul(["6061 aluminum alloy","45 steel (Chinese grade, comparable to AISI 1045)","Stainless steel"]),
 p("[Add tightest tolerance and largest part size]"),
 photo("CNC machining workshop"),
 h2("Heat and surface treatment"),
 p("Finishes arranged together with your machined parts:"),
 ul(["Natural aluminum","Anodizing: silver, black and blue","Gold passivation","Bright polishing","Quenching and tempering for steel parts"]),
 h2("How a CNC order runs"),
 ol(["<strong>Drawing confirmation</strong>","<strong>Quote and sample</strong>","<strong>CNC machining</strong>","<strong>Surface treatment</strong>","<strong>Dimensional inspection</strong>, with an inspection report on request","<strong>Shipment and delivery</strong>"]),
 h2("Prototypes to volume production"),
 p("Small-batch samples to validate a design, then stable volume production from the same team."),
 buttons(("Send a drawing for a quote","/get-a-quote/"))
])
pages.append(("Capabilities","capabilities",cap))

ind = "\n\n".join([
 p("We support innovative technology companies across many hardware sectors."),
 cols([h(3,"Automotive"),p("Plastic components and tooling for automotive suppliers.")],
      [h(3,"Smart electronics"),p("Housings, sensor enclosures and electronic module shells.")],
      [h(3,"Cycling and sports"),p("Molded parts for sports and fitness equipment, including cycling trainer components.")]),
 cols([h(3,"Medical devices"),p("Instrument housings and precision parts for medical device makers.")],
      [h(3,"Automation and robotics"),p("Precision CNC parts, jigs and fixtures for machine builders.")],
      [h(3,"New energy and packaging"),p("Tooling parts for new energy production and packaging machinery.")]),
 p("[Add 2–3 short case studies here: the part, the challenge, lead time and result]"),
 buttons(("Talk to us about your project","/get-a-quote/"))
])
pages.append(("Industries","industries",ind))

qual = "\n\n".join([
 p("Every order ships with an inspection report. First samples come with dimensional data so you can approve before production starts."),
 h2("Certifications"),
 p("[Add certificates held, e.g. ISO 9001, with certificate numbers and dates]"),
 h2("Inspection"),
 p("Machined parts go through dimensional inspection before surface treatment and shipment, and inspection reports are available on request."),
 p("[Add measuring equipment: CMM, height gauges, optical projectors and so on]"),
 h2("Confidentiality"),
 p("NDA available before you send files. Customer drawings are shared only with the engineers on your project."),
 photo("inspection or measuring room")
])
pages.append(("Quality","quality",qual))

about = "\n\n".join([
 h2("Two companies, one team"),
 p("<strong>Chengdu Jinshangde Mould Technology Development Co., Ltd.</strong> was founded in 2005 in the Hangtian Shijia Industrial Park, No. 889 Wenbai Avenue, Chengdu. With a 2,000 m² plant, it is a high-tech enterprise integrating product structure design, plastic mold design and manufacturing, and plastic part production.", raw=True),
 p("<strong>Chengdu Jinshangjin Intelligent Technology Co., Ltd.</strong> was established in 2025, after ten years of development, to meet demand for non-standard precision parts in intelligent manufacturing. It specializes in custom CNC machining with supporting surface treatment, offering full-chain service from drawing review to precision machining, surface treatment and delivery.", raw=True),
 photo("factory exterior or team photo"),
 h2("Contact"),
 p("No. 889 Wenbai Avenue, Longquanyi District, Chengdu, Sichuan, China<br>Tel / WeChat: +86 139 8009 4019<br>Email: [sales@yourdomain.com]", raw=True)
])
pages.append(("About","about",about))

quote = "\n\n".join([
 p("Upload STEP, IGES or PDF drawings and tell us about your project. We reply with a manufacturability review and quote within [X] working days."),
 p("<strong>[INSERT FORMINATOR QUOTE FORM HERE]</strong> Create the form in Forminator, then replace this line with its Shortcode block.", raw=True),
 h(3,"Fields to include in the form"),
 ul(["Name (required)","Company","Work email (required)","Service needed: Injection mold / Molded parts / CNC machined parts / Design and DFM review","Quantity and material","Project details","File upload: STEP, STP, IGES, PDF, ZIP; up to 50 MB","Checkbox: Send me an NDA to sign before I share files"]),
 p("Prefer email or phone? Write to [sales@yourdomain.com] or call +86 139 8009 4019.")
])
pages.append(("Get a Quote","get-a-quote",quote))

now=datetime.datetime(2026,12,24,0,10,0).strftime("%Y-%m-%d %H:%M:%S")
items=[]
for i,(title,slug,content) in enumerate(pages):
    assert "]]>" not in content
    items.append(f"""<item>
<title>{esc(title)}</title>
<link></link>
<pubDate>Tue, 15 Dec 2026 23:30:00 +0000</pubDate>
<dc:creator><![CDATA[admin]]></dc:creator>
<guid isPermaLink="false">jsd-import-{slug}</guid>
<description></description>
<content:encoded><![CDATA[{content}]]></content:encoded>
<excerpt:encoded><![CDATA[]]></excerpt:encoded>
<wp:post_id>{900+i}</wp:post_id>
<wp:post_date><![CDATA[{now}]]></wp:post_date>
<wp:post_date_gmt><![CDATA[{now}]]></wp:post_date_gmt>
<wp:post_modified><![CDATA[{now}]]></wp:post_modified>
<wp:post_modified_gmt><![CDATA[{now}]]></wp:post_modified_gmt>
<wp:comment_status><![CDATA[closed]]></wp:comment_status>
<wp:ping_status><![CDATA[closed]]></wp:ping_status>
<wp:post_name><![CDATA[{slug}]]></wp:post_name>
<wp:status><![CDATA[draft]]></wp:status>
<wp:post_parent>0</wp:post_parent>
<wp:menu_order>{i}</wp:menu_order>
<wp:post_type><![CDATA[page]]></wp:post_type>
<wp:post_password><![CDATA[]]></wp:post_password>
<wp:is_sticky>0</wp:is_sticky>
</item>""")
xml=f"""<?xml version="1.0" encoding="UTF-8" ?>
<rss version="2.0"
 xmlns:excerpt="http://wordpress.org/export/1.2/excerpt/"
 xmlns:content="http://purl.org/rss/1.0/modules/content/"
 xmlns:wfw="http://wellformedweb.org/CommentAPI/"
 xmlns:dc="http://purl.org/dc/elements/1.1/"
 xmlns:wp="http://wordpress.org/export/1.2/">
<channel>
<title>Jinshangde website pages</title>
<link>https://example.com</link>
<description>Pages for import</description>
<pubDate>Tue, 15 Dec 2026 23:30:00 +0000</pubDate>
<language>en-US</language>
<wp:wxr_version>1.2</wp:wxr_version>
<wp:base_site_url>https://example.com</wp:base_site_url>
<wp:base_blog_url>https://example.com</wp:base_blog_url>
<wp:author><wp:author_id>1</wp:author_id><wp:author_login><![CDATA[admin]]></wp:author_login><wp:author_email><![CDATA[]]></wp:author_email><wp:author_display_name><![CDATA[admin]]></wp:author_display_name><wp:author_first_name><![CDATA[]]></wp:author_first_name><wp:author_last_name><![CDATA[]]></wp:author_last_name></wp:author>
{chr(10).join(items)}
</channel>
</rss>
"""
open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"jinshangde-wordpress-pages.xml"),"w",encoding="utf-8").write(xml)
import xml.dom.minidom as m; m.parseString(xml.encode()); print("ok", len(xml))
