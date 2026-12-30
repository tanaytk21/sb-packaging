"""
SB Packaging static-site generator.

Edit the COMPANY settings below (phone, email, etc.), then run:
    python build.py
Every .html page in this folder is regenerated from the templates here.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent

# ------------------------------------------------------------------
# COMPANY SETTINGS  — replace the TODO values with real details
# ------------------------------------------------------------------
COMPANY = {
    "name": "SB Packaging",
    "tagline": "Corrugated Packaging Manufacturer",
    "established": 2007,
    "address_lines": ["H-39, Site-V, Kasna Industrial Area", "Greater Noida, Gautam Buddha Nagar", "Uttar Pradesh – 201310, India"],
    "address_short": "H-39, Site-V, Kasna, Greater Noida (U.P.)",
    "phone": "+91 00000 00000",          # TODO: real phone number
    "phone_tel": "+910000000000",        # TODO: same number, no spaces
    "phone_2": "",                       # TODO: optional second number
    "email": "info@sbpackaging.in",      # TODO: real email (also update assets/js/main.js)
    "hours": "Mon – Sat, 9:30 AM – 6:30 PM",
    "map_query": "Site V Kasna Greater Noida Uttar Pradesh",
}
YEARS = 2026 - COMPANY["established"]

# ------------------------------------------------------------------
# ICONS (inline SVG)
# ------------------------------------------------------------------
def icon(name):
    p = {
        "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
        "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
        "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
        "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
        "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
        "box": '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8"/>',
        "factory": '<path d="M2 20h20V9l-6 4V9l-6 4V4H2z"/><path d="M6 16h2M11 16h2M16 16h2"/>',
        "cog": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
        "ruler": '<path d="M21.3 8.7 8.7 21.3a1 1 0 0 1-1.4 0l-4.6-4.6a1 1 0 0 1 0-1.4L15.3 2.7a1 1 0 0 1 1.4 0l4.6 4.6a1 1 0 0 1 0 1.4z"/><path d="m7.5 10.5 2 2M10.5 7.5l2 2M13.5 4.5l2 2M4.5 13.5l2 2"/>',
        "print": '<path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
        "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/>',
        "truck": '<path d="M1 3h15v13H1zM16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
        "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
        "rupee": '<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3c6.7 0 6.7-10 0-10"/>',
        "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-6"/>',
        "fruit": '<path d="M12 7c-4 0-7 3-7 7s3 8 7 8 7-4 7-8-3-7-7-7z"/><path d="M12 7c0-2 1-4 3-5"/>',
        "roll": '<ellipse cx="7" cy="12" rx="4" ry="8"/><path d="M7 4h10c2.2 0 4 3.6 4 8s-1.8 8-4 8H7"/><ellipse cx="7" cy="12" rx="1.5" ry="3"/>',
        "sheet": '<path d="M3 7h18v10H3z"/><path d="M3 10h18M3 13h18M3 16h18"/>',
    }[name]
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'


LOGO_SVG = '''<svg viewBox="0 0 48 48" aria-hidden="true">
  <rect x="2" y="2" width="44" height="44" rx="10" fill="#10343B"/>
  <path d="M24 10 38 17v14l-14 7-14-7V17z" fill="#C9965B"/>
  <path d="M10 17l14 7 14-7M24 24v14" stroke="#10343B" stroke-width="2" fill="none"/>
  <path d="M17 13.5l14 7v5" stroke="#E2552D" stroke-width="3" fill="none"/>
</svg>'''

# ------------------------------------------------------------------
# PRODUCTS  (from the IndiaMART catalogue, grouped into 5 lines)
# ------------------------------------------------------------------
P = "assets/img/products/"
PRODUCTS = [
    {
        "slug": "corrugated-boxes", "icon": "box",
        "name": "Corrugated Boxes", "sub": "Plain · 3, 5 & 7 ply",
        "img": P + "corrugated-box.png", "gallery": [P + "corrugated-box.png", P + "packing-box.png"],
        "short": "Strong, lightweight shipping boxes for storage, transport and dispatch, made in-house in standard and custom sizes.",
        "long": ("Our corrugated boxes are the backbone of everyday shipping: light enough to keep freight costs down, "
                 "strong enough to survive stacking, handling and long road journeys. Each box is made at our Greater Noida "
                 "factory from quality kraft paper and can be made to your exact length, width, height and board grade."),
        "features": ["High bursting strength and edge-crush resistance", "Custom sizes for your product dimensions",
                     "3, 5 and 7 ply construction to match load weight", "Recyclable kraft paper, eco-friendly by design"],
        "specs": [("Construction", "3 / 5 / 7 ply"), ("Material", "Kraft paper, corrugated board"), ("Flute", "Narrow & broad flute options"),
                  ("Sizes", "Custom, made to order"), ("Finish", "Plain / one-colour print"), ("Usage", "Shipping, storage, export")],
        "variants": [("Corrugated Box", "Standard RSC shipping box", P + "corrugated-box.png"),
                     ("Corrugated Packing Box", "General-purpose packing box", P + "packing-box.png"),
                     ("Corrugated Packaging Box", "Box sheet / flat-pack", None),
                     ("3 Layer Corrugated Box", "Light-duty 3 ply box", None)],
    },
    {
        "slug": "printed-corrugated-boxes", "icon": "print",
        "name": "Printed Corrugated Boxes", "sub": "Branded · Retail-ready",
        "img": P + "bear-box.png", "gallery": [P + "bear-box.png", P + "printed-sheet.png"],
        "short": "Corrugated boxes printed with your logo, product details and handling marks, so every carton advertises your brand.",
        "long": ("Turn every shipment into a brand touch-point. Our printed corrugated boxes combine the protection of "
                 "corrugated board with crisp, consistent printing of your logo, product information, barcodes and handling "
                 "instructions. They are ideal for FMCG, consumer goods, e-commerce dispatch and gift packaging."),
        "features": ["Sharp, long-lasting print on kraft or white top liner", "Logo, product details, barcodes and handling symbols",
                     "Custom shapes including bear / display boxes", "Consistent colour across repeat orders"],
        "specs": [("Construction", "3 / 5 ply"), ("Print", "1 – 4 colour flexo"), ("Top liner", "Kraft / white / semi-white"),
                  ("Sizes", "Custom, made to order"), ("Styles", "RSC, die-cut, display, bear box"), ("Usage", "Retail, FMCG, e-commerce, gifting")],
        "variants": [("Bear Packaging Box", "Printed display carton", P + "bear-box.png"),
                     ("Printed Corrugated Box", "Branded shipping carton", None),
                     ("Corrugated Cardboard Printed Sheet", "Printed board sheet", P + "printed-sheet.png")],
    },
    {
        "slug": "corrugated-rolls", "icon": "roll",
        "name": "Corrugated Rolls", "sub": "2 ply · Wrapping & cushioning",
        "img": P + "corrugated-roll.png", "gallery": [P + "corrugated-roll.png", P + "packaging-roll.png", P + "roll-10mm.png"],
        "short": "Flexible corrugated rolls for wrapping, cushioning and protecting furniture, glass, machinery parts and odd-shaped goods.",
        "long": ("Corrugated rolls are the most versatile protective packaging on a factory floor. The fluted layer "
                 "absorbs shocks and the roll can be cut to any length, so it wraps around furniture, glassware, pipes, "
                 "machine parts and other irregular items. We supply rolls in a range of widths and flute sizes for "
                 "manufacturers, movers and warehouses."),
        "features": ["Cut-to-length flexibility, so nothing is wasted", "Excellent cushioning against scratches and impact",
                     "Available in multiple widths and flute heights", "Lightweight and fully recyclable"],
        "specs": [("Construction", "2 ply (single-face)"), ("Flute height", "Including 10 mm options"), ("Widths", "Standard & custom"),
                  ("Roll length", "As per requirement"), ("Material", "Kraft paper"), ("Usage", "Wrapping, cushioning, void fill")],
        "variants": [("Corrugated Roll", "Standard wrapping roll", P + "corrugated-roll.png"),
                     ("Corrugated Packaging Roll", "Bundled packaging roll", P + "packaging-roll.png"),
                     ("Corrugate Packaging Roll – 10 mm", "Box paper, 10 mm flute", P + "roll-10mm.png")],
    },
    {
        "slug": "corrugated-sheets", "icon": "sheet",
        "name": "Corrugated Sheets", "sub": "Board · Pads & partitions",
        "img": P + "sheet-12mm.png", "gallery": [P + "sheet-12mm.png", P + "printed-sheet.png"],
        "short": "Flat corrugated board sheets and pads for layer separation, box-making, partitions and surface protection.",
        "long": ("Our corrugated sheets give you rigid, flat board for layer pads between stacked goods, partitions "
                 "inside cartons, pallet protection or making your own boxes. Sheets are supplied cut to size in plain "
                 "or printed form, including 12 mm paper sheet for heavier protection."),
        "features": ["Cut to your exact sheet size", "Ideal as layer pads, separators and partitions",
                     "Plain or printed finish", "Thicknesses including 12 mm board"],
        "specs": [("Construction", "3 / 5 ply"), ("Thickness", "Including 12 mm"), ("Sizes", "Cut to size"),
                  ("Finish", "Plain / printed"), ("Material", "Kraft paper board"), ("Usage", "Pads, partitions, box-making")],
        "variants": [("Paper Sheet 12 mm", "Heavy board sheet", P + "sheet-12mm.png"),
                     ("Corrugated Cardboard Printed Sheet", "Printed sheet", P + "printed-sheet.png")],
    },
    {
        "slug": "fruit-containers", "icon": "fruit",
        "name": "Fruit Containers", "sub": "Ventilated · Food-safe",
        "img": P + "fruit-container.png", "gallery": [P + "fruit-container.png"],
        "short": "Ventilated corrugated fruit and vegetable boxes that keep produce fresh and undamaged from farm to market.",
        "long": ("Fresh produce needs packaging that breathes. Our corrugated fruit containers have ventilation holes "
                 "for airflow, strong stacking strength for mandi and cold-storage handling, and clean kraft surfaces that "
                 "are safe for food contact. They suit apples, mangoes, grapes, tomatoes, vegetables and more."),
        "features": ["Ventilation holes keep produce fresh for longer", "Strong stacking strength for transport & cold storage",
                     "Food-safe kraft paper", "Custom sizes for 5 kg, 10 kg, 20 kg and more"],
        "specs": [("Construction", "3 / 5 ply"), ("Ventilation", "Punched air holes"), ("Capacity", "Custom (e.g. 5 – 20 kg)"),
                  ("Print", "Plain / branded"), ("Material", "Food-grade kraft"), ("Usage", "Fruits, vegetables, agri-produce")],
        "variants": [("Fruit Container", "Ventilated produce box", P + "fruit-container.png")],
    },
]

INDUSTRIES = ["FMCG", "E-commerce", "Fruits & Agriculture", "Electronics", "Auto Components", "Pharmaceuticals",
              "Textiles & Garments", "Furniture", "Engineering Goods", "Food & Beverage", "Home Appliances", "Export Houses"]

WHY_SHORT = [
    ("factory", "Own factory in Greater Noida", "Manufacturing under one roof means tighter quality control and faster turnaround."),
    ("ruler", "Made to your size", "Every box, roll and sheet can be produced to the exact dimensions you need."),
    ("shield", "Strength you can trust", "Quality kraft and the right ply grade keep your goods safe in transit."),
    ("print", "Branded printing", "Put your logo and product details on every carton you ship."),
    ("rupee", "Factory-direct pricing", "No middlemen. Competitive rates on small and bulk orders alike."),
    ("truck", "On-time delivery", "Reliable dispatch across Delhi NCR and beyond, when you need it."),
]

REASONS = [
    ("In-house manufacturing", "From board to finished box at our own Greater Noida unit."),
    (f"{YEARS}+ years of experience", f"Serving businesses continuously since {COMPANY['established']}."),
    ("Custom sizes, no fuss", "Boxes made for your product, not the other way round."),
    ("Right ply for every load", "3, 5 and 7 ply options matched to weight and handling."),
    ("Quality kraft paper", "Selected raw material for consistent strength."),
    ("Branded printing", "Logos, barcodes and handling marks printed cleanly."),
    ("Small & bulk orders", "We support growing businesses and large manufacturers alike."),
    ("Competitive pricing", "Factory-direct rates with no hidden costs."),
    ("Quick sampling", "Approve a sample before full production starts."),
    ("Consistent repeat orders", "Same size, same strength, every time you reorder."),
    ("Timely dispatch", "Production planned around your delivery dates."),
    ("Eco-friendly packaging", "Corrugated board is recyclable and biodegradable."),
    ("Strong NCR connectivity", "Located in Kasna, close to Noida, Delhi and the Yamuna Expressway."),
    ("Responsive support", "Talk directly to the people who make your boxes."),
    ("Long-term partnerships", "Many clients have stayed with us for years."),
]

STEPS = [
    ("Share your requirement", "Tell us the product, size, quantity and whether you need printing."),
    ("Design & sample", "We suggest the right ply and board, then make a sample for approval."),
    ("Production", "Your order is manufactured at our Greater Noida factory with quality checks."),
    ("Dispatch", "Packed, counted and delivered to your door on schedule."),
]

# ------------------------------------------------------------------
# BLOG
# ------------------------------------------------------------------
BLOG = [
    {
        "slug": "how-to-choose-3-5-7-ply-boxes", "tag": "Guides", "mins": 5, "date": "12 Dec 2026", "cover": "a", "icon": "box",
        "title": "3, 5 or 7 Ply? How to Choose the Right Corrugated Box",
        "excerpt": "Ply count decides how much weight a box can carry and how well it stacks. Here's a simple way to choose.",
        "body": [
            ("p", "The word “ply” simply means the number of paper layers in a corrugated board. More layers mean more strength, but also more weight and cost. Picking the right grade protects your goods without overspending."),
            ("h2", "3 ply: light and economical"),
            ("p", "A 3 ply board has two flat liners and one fluted layer. It suits lightweight items up to roughly 5–7 kg: garments, cosmetics, small electronics, e-commerce parcels and retail packaging."),
            ("h2", "5 ply: the all-rounder"),
            ("p", "With two fluted layers, 5 ply boxes handle heavier loads, typically up to around 20 kg, and survive multi-level stacking in warehouses. They are the most common choice for FMCG cartons, appliances and auto parts."),
            ("h2", "7 ply: heavy-duty and export"),
            ("p", "7 ply board has three fluted layers and is built for heavy, fragile or high-value goods, long-distance freight and export shipments where boxes are handled many times."),
            ("h2", "Other factors that matter"),
            ("ul", ["Stacking height in your warehouse or truck", "Humidity and cold-storage conditions", "Whether the product itself supports the box (e.g. bottles vs. loose items)", "Transit distance and number of handling points"]),
            ("p", "Not sure? Send us your product weight and dimensions and we'll recommend the right board, then make a sample before you commit."),
        ],
    },
    {
        "slug": "corrugated-rolls-vs-bubble-wrap", "tag": "Comparison", "mins": 4, "date": "28 Nov 2026", "cover": "b", "icon": "roll",
        "title": "Corrugated Rolls vs Bubble Wrap: Which Protects Better?",
        "excerpt": "Both cushion your products, but they behave very differently on cost, sustainability and protection.",
        "body": [
            ("p", "When it comes to wrapping furniture, glass or machine parts, the two most common choices are corrugated rolls and plastic bubble wrap. Each has a place, but corrugated rolls win more often than people expect."),
            ("h2", "Protection"),
            ("p", "Bubble wrap is good against light knocks, but bubbles can burst under sustained pressure. Corrugated rolls give a firmer barrier that resists scratches, edge damage and compression, which is ideal for corners and flat surfaces."),
            ("h2", "Cost"),
            ("p", "Corrugated rolls are generally more economical per metre and can be cut exactly to length, so there's less waste."),
            ("h2", "Sustainability"),
            ("p", "Corrugated board is made from paper, is widely recycled and biodegrades. Plastic bubble wrap is far harder to recycle and increasingly frowned upon by end customers."),
            ("h2", "Our recommendation"),
            ("ul", ["Use corrugated rolls for furniture, panels, pipes, glass and machine parts", "Use bubble wrap only for very small, delicate electronics", "Combine corrugated rolls with corrugated boxes for a fully recyclable shipment"]),
        ],
    },
    {
        "slug": "packaging-for-fresh-fruit", "tag": "Industry", "mins": 4, "date": "14 Nov 2026", "cover": "c", "icon": "fruit",
        "title": "Keeping Fruit Fresh: What Makes a Good Produce Box",
        "excerpt": "Ventilation, stacking strength and moisture resistance are the three things every fruit box needs.",
        "body": [
            ("p", "Fresh produce keeps respiring after it's harvested. The right packaging slows spoilage, prevents bruising and survives the trip through mandis, trucks and cold stores."),
            ("h2", "1. Ventilation"),
            ("p", "Air holes let heat and moisture escape, preventing condensation and rot. Hole size and placement should match the fruit and whether it will go into cold storage."),
            ("h2", "2. Stacking strength"),
            ("p", "Produce boxes are stacked high and handled roughly. A 5 ply board with the right flute keeps the bottom box from collapsing onto the fruit inside."),
            ("h2", "3. Moisture resistance"),
            ("p", "Cold storage and humid conditions weaken paper. Choosing the right kraft grade, and sizing the box properly, helps boxes stay strong."),
            ("p", "SB Packaging makes ventilated fruit containers in custom sizes for growers, traders and exporters. Ask us for a sample."),
        ],
    },
    {
        "slug": "printed-boxes-branding", "tag": "Branding", "mins": 3, "date": "30 Oct 2026", "cover": "a", "icon": "print",
        "title": "Why Printed Corrugated Boxes Are Your Cheapest Advertising",
        "excerpt": "Your shipping box is seen by warehouse staff, couriers and customers. Make it work for your brand.",
        "body": [
            ("p", "Every carton you send travels through dozens of hands before it reaches your customer. A plain brown box says nothing; a printed box introduces your brand every time."),
            ("h2", "What to print"),
            ("ul", ["Your logo and brand colours", "Product name, variant and quantity", "Barcodes for faster warehouse handling", "Handling symbols: this side up, fragile, keep dry"]),
            ("h2", "Does it cost much more?"),
            ("p", "Flexo printing on corrugated board adds only a small cost per box at volume, far less than most other forms of advertising, while also reducing picking errors in warehouses."),
            ("p", "We print 1 to 4 colours on kraft or white top liners. Share your artwork and we'll prepare a proof."),
        ],
    },
    {
        "slug": "reduce-packaging-costs", "tag": "Tips", "mins": 4, "date": "16 Oct 2026", "cover": "b", "icon": "chart",
        "title": "5 Practical Ways to Reduce Your Packaging Costs",
        "excerpt": "Small changes to box size, board grade and ordering patterns can save a surprising amount.",
        "body": [
            ("p", "Packaging is a recurring cost that's easy to overlook. Here are five changes we regularly help our customers make."),
            ("h2", "1. Right-size your boxes"),
            ("p", "Oversized boxes waste board, need more filler and cost more to ship. A custom size that fits your product snugly often pays for itself quickly."),
            ("h2", "2. Don't over-spec the ply"),
            ("p", "If a 5 ply box is doing a 3 ply job, you're paying for strength you don't need. Test a lighter board."),
            ("h2", "3. Order in planned batches"),
            ("p", "Regular, forecast orders let your manufacturer plan production and offer better rates than urgent one-off orders."),
            ("h2", "4. Standardise sizes"),
            ("p", "Fewer box sizes mean larger runs per size and simpler inventory."),
            ("h2", "5. Buy factory-direct"),
            ("p", "Working directly with a manufacturer like SB Packaging removes trader margins and gives you a direct line for changes."),
        ],
    },
    {
        "slug": "sustainable-corrugated-packaging", "tag": "Sustainability", "mins": 3, "date": "2 Oct 2026", "cover": "c", "icon": "leaf",
        "title": "Corrugated Packaging and Sustainability: The Facts",
        "excerpt": "Corrugated board is among the most recycled packaging materials in the world. Here's why it matters.",
        "body": [
            ("p", "Customers and regulators are paying more attention to packaging waste. Corrugated board is well placed to meet that demand."),
            ("h2", "Recyclable and biodegradable"),
            ("p", "Corrugated boxes are made from paper fibres that can be recycled many times. When they do reach the end of their life, they break down naturally."),
            ("h2", "Recycled content"),
            ("p", "Much of the kraft paper used in corrugated board already contains recycled fibre, closing the loop."),
            ("h2", "Replacing plastics"),
            ("p", "Corrugated rolls, pads and partitions can replace plastic fillers and wraps in many applications, letting you ship plastic-free."),
            ("p", "Talk to us about switching more of your packaging to paper-based alternatives."),
        ],
    },
]

# ------------------------------------------------------------------
# LAYOUT
# ------------------------------------------------------------------
NAV = [("Home", "index.html"), ("About", "about.html"), ("Products", "products.html"),
       ("Why Us", "why-us.html"), ("Blog", "blog.html"), ("Contact", "contact.html")]


def head(title, desc, root):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600;12..96,700;12..96,800&family=Karla:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/style.css">
</head>
<body>'''


def header(active, root):
    links = []
    for label, href in NAV:
        cls = ' class="active"' if label == active else ""
        if label == "Products":
            sub = "".join(f'<a href="{root}products/{p["slug"]}.html">{p["name"]}</a>' for p in PRODUCTS)
            links.append(f'<div class="dropdown"><a href="{root}{href}"{cls}>Products ▾</a><div class="dropdown-menu">{sub}</div></div>')
        else:
            links.append(f'<a href="{root}{href}"{cls}>{label}</a>')
    c = COMPANY
    return f'''
<div class="topbar"><div class="container">
  <span>{icon("pin")} {c["address_short"]}</span>
  <span><a href="mailto:{c["email"]}" class="hide-sm">{c["email"]}</a> &nbsp;·&nbsp; <a href="tel:{c["phone_tel"]}">{c["phone"]}</a></span>
</div></div>
<header class="header"><div class="container">
  <a href="{root}index.html" class="logo" aria-label="SB Packaging home">{LOGO_SVG}<span><strong>SB Packaging</strong><small>Est. {c["established"]} · Greater Noida</small></span></a>
  <nav class="nav" aria-label="Main">{"".join(links)}</nav>
  <div class="header-cta">
    <a href="tel:{c["phone_tel"]}" class="btn btn--ghost">{icon("phone")} Call</a>
    <a href="{root}contact.html" class="btn btn--primary">Get a Quote</a>
    <button class="menu-toggle" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</div></header>
<main>'''


def footer(root):
    c = COMPANY
    explore = "".join(f'<li><a href="{root}{h}">{l}</a></li>' for l, h in NAV)
    prods = "".join(f'<li><a href="{root}products/{p["slug"]}.html">{p["name"]}</a></li>' for p in PRODUCTS)
    phone2 = f'<br><a href="tel:{c["phone_2"].replace(" ", "")}">{c["phone_2"]}</a>' if c["phone_2"] else ""
    return f'''</main>
<footer class="footer">
  <div class="flute-rule"></div>
  <div class="container footer-grid">
    <div>
      <a href="{root}index.html" class="logo">{LOGO_SVG}<span><strong>SB Packaging</strong><small>Est. {c["established"]}</small></span></a>
      <p>Manufacturer of corrugated boxes, printed cartons, corrugated rolls, sheets and fruit containers. Made in Greater Noida since {c["established"]}.</p>
    </div>
    <div><h4>Explore</h4><ul>{explore}</ul></div>
    <div><h4>Products</h4><ul>{prods}</ul></div>
    <div><h4>Get in touch</h4><ul>
      <li class="contact-line">{icon("pin")}<span>{"<br>".join(c["address_lines"])}</span></li>
      <li class="contact-line">{icon("phone")}<span><a href="tel:{c["phone_tel"]}">{c["phone"]}</a>{phone2}</span></li>
      <li class="contact-line">{icon("mail")}<a href="mailto:{c["email"]}">{c["email"]}</a></li>
      <li class="contact-line">{icon("clock")}<span>{c["hours"]}</span></li>
    </ul></div>
  </div>
  <div class="container footer-bottom">
    <span>© {c["established"]}–<span data-year>2026</span> SB Packaging. All rights reserved.</span>
    <span>Corrugated packaging manufacturer · Greater Noida, Uttar Pradesh</span>
  </div>
</footer>
<a href="tel:{c["phone_tel"]}" class="float-call" aria-label="Call SB Packaging">{icon("phone")}</a>
<script src="{root}assets/js/main.js"></script>
</body>
</html>'''


def page(path, title, desc, active, body):
    root = "../" * path.count("/")
    html = head(title, desc, root) + header(active, root) + body(root) + footer(root)
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")
    print("built", path)


def page_hero(root, crumbs, tape, h1, lead):
    cr = f'<a href="{root}index.html">Home</a>' + "".join(
        f'<span>/</span>{f"<a href={chr(34)}{root}{h}{chr(34)}>{l}</a>" if h else l}' for l, h in crumbs)
    return f'''
<section class="page-hero"><div class="container">
  <div class="crumbs">{cr}</div>
  <span class="tape">{tape}</span>
  <h1>{h1}</h1>
  <p>{lead}</p>
</div></section>'''


def product_card(p, root, i, feature=False):
    cls = "pcard pcard--feature reveal" if feature else "pcard reveal"
    return f'''
<a href="{root}products/{p["slug"]}.html" class="{cls}">
  <div class="thumb"><span class="num">0{i}</span><img src="{root}{p["img"]}" alt="{p["name"]}" loading="lazy"></div>
  <div class="body">
    <span class="sub">{p["sub"]}</span>
    <h3>{p["name"]}</h3>
    <p>{p["short"]}</p>
    <span class="more">View product {icon("arrow")}</span>
  </div>
</a>'''


def cta(root):
    c = COMPANY
    return f'''
<section class="section--tight"><div class="container">
  <div class="cta-band reveal">
    <div><h2>Need boxes made to measure?</h2><p>Send us your size, quantity and print requirement. We'll come back with a quote and sample.</p></div>
    <div class="actions">
      <a href="{root}contact.html" class="btn btn--light">Request a quote</a>
      <a href="tel:{c["phone_tel"]}" class="btn btn--outline-light">{icon("phone")} {c["phone"]}</a>
    </div>
  </div>
</div></section>'''


def post_card(b, root):
    return f'''
<a href="{root}blog/{b["slug"]}.html" class="post reveal">
  <div class="cover cover--{b["cover"]}">{icon(b["icon"])}</div>
  <div class="body">
    <div class="meta"><span class="tag">{b["tag"]}</span><span>{b["mins"]} min read</span><span>{b["date"]}</span></div>
    <h3>{b["title"]}</h3>
    <p>{b["excerpt"]}</p>
    <span class="more" style="color:var(--tomato);font-weight:700">Read article →</span>
  </div>
</a>'''

# ------------------------------------------------------------------
# PAGES
# ------------------------------------------------------------------
def home(root):
    c = COMPANY
    why = "".join(f'<div class="why-item reveal"><div class="icon">{icon(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in WHY_SHORT)
    steps = "".join(f'<div class="step reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in STEPS)
    inds = "".join(f"<span>{x}</span>" for x in INDUSTRIES)
    cards = product_card(PRODUCTS[0], root, 1, feature=True) + "".join(product_card(p, root, i + 2) for i, p in enumerate(PRODUCTS[1:]))
    posts = "".join(post_card(b, root) for b in BLOG[:3])
    return f'''
<section class="hero"><div class="container hero-grid">
  <div class="reveal">
    <span class="tape">Greater Noida · Since {c["established"]}</span>
    <h1>Corrugated packaging, <em>built to carry</em> your business.</h1>
    <p class="lead">SB Packaging manufactures corrugated boxes, printed cartons, corrugated rolls, board sheets and fruit containers at our own factory in Greater Noida, made to your size and strength.</p>
    <div class="hero-actions">
      <a href="{root}products.html" class="btn btn--primary">Explore products {icon("arrow")}</a>
      <a href="{root}contact.html" class="btn btn--ghost">Request a quote</a>
    </div>
  </div>
  <div class="hero-art reveal" aria-hidden="true">
    <div class="stack s1"><img src="{root}{P}packing-box.png" alt=""></div>
    <div class="stack s2"><img src="{root}{P}corrugated-roll.png" alt=""></div>
    <div class="stack s3"><img src="{root}{P}fruit-container.png" alt=""></div>
    <div class="stamp"><span><b>{YEARS}+</b><small>Years of<br>making boxes</small></span></div>
  </div>
</div>
<div class="ribbon"><div class="container">
  <div class="stat"><b>{c["established"]}</b><span>Year established</span></div>
  <div class="stat"><b>{YEARS}+</b><span>Years of experience</span></div>
  <div class="stat"><b>12+</b><span>Packaging products</span></div>
  <div class="stat"><b>100%</b><span>In-house manufacturing</span></div>
</div></div>
</section>

<section class="section"><div class="container split">
  <div class="photo-frame reveal">
    <img src="{root}{P}board-1.png" alt="SB Packaging factory signboard at Site-V, Kasna, Greater Noida">
    <div class="caption"><b>Our factory</b>H-39, Site-V, Kasna, Greater Noida</div>
  </div>
  <div class="reveal">
    <span class="tape">Who we are</span>
    <h2>Corrugated box manufacturer in Greater Noida</h2>
    <p style="margin-top:18px">Since {c["established"]}, SB Packaging has supplied manufacturers, traders, growers and exporters with dependable corrugated packaging. Everything we sell is produced at our factory in Kasna, Greater Noida, which gives us full control over quality, sizing and delivery.</p>
    <p>From plain 3 ply shipping cartons to printed retail boxes, flexible corrugated rolls and ventilated fruit containers, we build packaging that protects your products and fits your budget.</p>
    <a href="{root}about.html" class="link">Read our story {icon("arrow")}</a>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="container">
  <div class="section-head">
    <div><span class="tape">Our products</span><h2>Packaging for every load.</h2><p>Five product lines, all made to order in our own factory.</p></div>
    <a href="{root}products.html" class="btn btn--ghost">View all products</a>
  </div>
  <div class="product-grid">{cards}</div>
</div></section>

<section class="section why"><div class="container">
  <div class="section-head">
    <div><span class="tape">Why SB Packaging</span><h2>Six reasons businesses keep reordering.</h2></div>
    <a href="{root}why-us.html" class="btn btn--outline-light">All 15 reasons</a>
  </div>
  <div class="why-grid">{why}</div>
</div></section>

<section class="section"><div class="container">
  <div class="center reveal"><span class="tape">How it works</span><h2>From enquiry to delivery in four steps</h2></div>
  <div class="steps" style="margin-top:48px">{steps}</div>
</div></section>

<section class="section flutes" style="background-color:var(--paper-2)"><div class="container center">
  <span class="tape tape--dark">Industries we serve</span>
  <h2>Packaging trusted across sectors</h2>
  <p style="max-width:600px;margin:14px auto 0">Our boxes, rolls and sheets protect products for businesses of every size across Delhi NCR and North India.</p>
  <div class="industries">{inds}</div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head"><div><span class="tape">From the blog</span><h2>Packaging know-how</h2></div><a href="{root}blog.html" class="btn btn--ghost">All articles</a></div>
  <div class="blog-grid">{posts}</div>
</div></section>
''' + cta(root)


def about(root):
    c = COMPANY
    facts = [("Nature of business", "Manufacturer"), ("Established", str(c["established"])),
             ("Headquarters", "Greater Noida, U.P."), ("Factory", "Site-V, Kasna, Greater Noida"),
             ("Core products", "Corrugated packaging"), ("Product range", "12+ products"),
             ("Markets served", "Delhi NCR & North India"), ("Order type", "Custom, small & bulk")]
    fl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    attrs = ["High strength", "Lightweight", "Custom sizes", "Cost effective", "Recyclable", "Moisture resistant",
             "Precise dimensions", "Sharp printing", "Easy to assemble", "Stack-friendly", "Food-safe options"]
    ch = "".join(f"<span>{a}</span>" for a in attrs)
    team = [("Production", "Corrugation, cutting, creasing and stitching / gluing."), ("Design & sampling", "Box sizing, die-lines and print layout."),
            ("Printing", "Flexo printing of logos, text and barcodes."), ("Quality control", "Checks on board, dimensions and print."),
            ("Dispatch & logistics", "Packing, counting and on-time delivery."), ("Customer support", "Quotes, order updates and after-sales.")]
    tl = "".join(f"<div><b>{t}</b><br><span style='color:var(--ink-soft)'>{d}</span></div>" for t, d in team)
    return page_hero(root, [("About", None)], f"Since {c['established']}", f"{YEARS} years of making boxes that work.",
                     "SB Packaging is a Greater Noida-based manufacturer of corrugated packaging, serving businesses across Delhi NCR with boxes, rolls, sheets and containers made in our own factory.") + f'''
<section class="section"><div class="container split">
  <div class="reveal">
    <span class="tape">Our story</span>
    <h2>Rooted in Greater Noida, built on reliability</h2>
    <p style="margin-top:18px">SB Packaging was founded in {c["established"]} with a simple aim: give local businesses strong, well-made corrugated packaging at fair prices, delivered on time. What began as a small unit has grown into a full manufacturing operation at Site-V, Kasna, in the heart of Greater Noida's industrial belt.</p>
    <p>Today we produce plain and printed corrugated boxes, corrugated rolls, board sheets and ventilated fruit containers for manufacturers, traders, e-commerce sellers, growers and exporters. Because everything is made in-house, we can match your exact sizes, recommend the right board grade and keep repeat orders consistent.</p>
  </div>
  <div class="photo-frame reveal">
    <img src="{root}{P}board-2.png" alt="SB Packaging factory, Greater Noida">
    <div class="caption"><b>Est. {c["established"]}</b>Proudly manufacturing in Uttar Pradesh</div>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="container">
  <div class="split" style="align-items:start">
    <div class="reveal">
      <span class="tape">Company profile</span>
      <h2>Basic information</h2>
      <p style="margin-top:14px">Our USP is simple: factory-direct corrugated packaging, made to measure, with the flexibility to handle both small trial runs and large repeat orders.</p>
      <dl class="facts" style="margin-top:28px">{fl}</dl>
    </div>
    <div class="reveal">
      <span class="tape">Our journey</span>
      <h2>Milestones</h2>
      <div class="timeline" style="margin-top:28px">
        <div class="t"><b>{c["established"]}</b><p>SB Packaging founded in Greater Noida, supplying corrugated boxes to local industry.</p></div>
        <div class="t"><b>Growth</b><p>Product range extended to corrugated rolls, board sheets and printed cartons.</p></div>
        <div class="t"><b>Kasna factory</b><p>Manufacturing consolidated at H-39, Site-V, Kasna Industrial Area.</p></div>
        <div class="t"><b>Today</b><p>12+ products, including ventilated fruit containers, serving businesses across North India.</p></div>
      </div>
    </div>
  </div>
</div></section>

<section class="section flutes" style="background-color:var(--paper-2)"><div class="container">
  <div class="reveal"><span class="tape tape--dark">Our team</span><h2>The people behind the production</h2>
  <p style="max-width:640px;margin-top:12px">A dedicated, hands-on team runs every stage of the process, from first sample to final dispatch.</p></div>
  <div class="team-list">{tl}</div>
</div></section>

<section class="section"><div class="container center">
  <span class="tape">Product attributes</span><h2>What goes into every SB box</h2>
  <div class="chips" style="justify-content:center;margin-top:30px">{ch}</div>
</div></section>
''' + cta(root)


def products(root):
    cards = "".join(product_card(p, root, i + 1) for i, p in enumerate(PRODUCTS))
    return page_hero(root, [("Products", None)], "Our products", "A complete corrugated packaging range.",
                     "Five product lines and 12+ products, all manufactured at our Greater Noida factory and available in custom sizes.") + f'''
<section class="section"><div class="container"><div class="product-grid">{cards}</div></div></section>
''' + cta(root)


def product_page(p, idx):
    def body(root):
        c = COMPANY
        thumbs = "".join(f'<button class="{"on" if i == 0 else ""}" data-src="{root}{g}" aria-label="View image {i+1}"><img src="{root}{g}" alt=""></button>'
                         for i, g in enumerate(p["gallery"])) if len(p["gallery"]) > 1 else ""
        feats = "".join(f"<li>{f}</li>" for f in p["features"])
        specs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in p["specs"])
        var = "".join(f'''<div class="variant reveal"><div class="thumb">{f'<img src="{root}{img}" alt="{n}" loading="lazy">' if img else f'<div class="ph">{n}</div>'}</div>
          <div class="body"><h3>{n}</h3><small>{d}</small><br><a href="{root}contact.html?product={p["slug"]}">Get latest price →</a></div></div>''' for n, d, img in p["variants"])
        nxt = PRODUCTS[(idx + 1) % len(PRODUCTS)]
        return page_hero(root, [("Products", "products.html"), (p["name"], None)], p["sub"], p["name"], p["short"]) + f'''
<section class="section"><div class="container pd-grid">
  <div class="pd-gallery reveal">
    <div class="main"><img src="{root}{p["img"]}" alt="{p["name"]}"></div>
    <div class="pd-thumbs">{thumbs}</div>
  </div>
  <div class="pd-info reveal">
    <span class="tape">Overview</span>
    <h2 style="margin-bottom:14px">About our {p["name"].lower()}</h2>
    <p>{p["long"]}</p>
    <h3 style="margin-top:30px">Key features</h3>
    <ul class="features">{feats}</ul>
    <h3>Specifications</h3>
    <table class="spec">{specs}</table>
    <div class="pd-actions">
      <a href="{root}contact.html?product={p["slug"]}" class="btn btn--primary">Enquire now {icon("arrow")}</a>
      <a href="tel:{c["phone_tel"]}" class="btn btn--ghost">{icon("phone")} {c["phone"]}</a>
    </div>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="container">
  <div class="section-head"><div><span class="tape">Available variants</span><h2>Showing all {len(p["variants"])} results</h2></div></div>
  <div class="variants">{var}</div>
</div></section>

<section class="section" style="padding-top:0"><div class="container">
  <div class="section-head"><div><span class="tape">Up next</span><h2>Explore more products</h2></div><a href="{root}products.html" class="btn btn--ghost">View all</a></div>
  <div class="product-grid">{product_card(nxt, root, (idx + 1) % len(PRODUCTS) + 1, feature=True)}</div>
</div></section>
''' + cta(root)
    return body


def why_us(root):
    rs = "".join(f'<div class="reason reveal"><span class="n">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(REASONS))
    return page_hero(root, [("Why Us", None)], "Why SB Packaging", "Packaging you can rely on, order after order.",
                     f"For {YEARS} years, businesses across Delhi NCR have trusted SB Packaging for strong, well-made corrugated packaging. Here's why.") + f'''
<section class="section"><div class="container"><div class="reasons">{rs}</div></div></section>
<section class="section why" style="margin-top:0"><div class="container center">
  <span class="tape">Ready to start?</span>
  <h2>Experience the SB Packaging difference</h2>
  <p style="max-width:560px;margin:14px auto 30px">Tell us what you ship and we'll recommend the right box, then make a sample before you order.</p>
  <a href="{root}contact.html" class="btn btn--primary">Get in touch {icon("arrow")}</a>
</div></section>'''


def blog(root):
    cards = "".join(post_card(b, root) for b in BLOG)
    return page_hero(root, [("Blog", None)], "Packaging notes", "Insights from the factory floor.",
                     "Practical guides on choosing, using and saving money on corrugated packaging.") + f'''
<section class="section"><div class="container"><div class="blog-grid">{cards}</div></div></section>''' + cta(root)


def article(b):
    def body(root):
        parts = []
        for kind, val in b["body"]:
            if kind == "ul":
                parts.append("<ul>" + "".join(f"<li>{x}</li>" for x in val) + "</ul>")
            else:
                parts.append(f"<{kind}>{val}</{kind}>")
        others = "".join(post_card(o, root) for o in [o for o in BLOG if o is not b][:3])
        return page_hero(root, [("Blog", "blog.html"), (b["tag"], None)], f'{b["tag"]} · {b["mins"]} min read', b["title"], b["excerpt"]) + f'''
<section class="section"><div class="container">
  <article class="article">
    <div class="cover cover--{b["cover"]}">{icon(b["icon"])}</div>
    <p style="font-size:.9rem;color:var(--ink-soft)">By SB Packaging · {b["date"]}</p>
    {"".join(parts)}
    <p style="margin-top:30px"><a href="{root}contact.html" class="btn btn--primary">Talk to our team</a></p>
  </article>
</div></section>
<section class="section" style="padding-top:0"><div class="container">
  <div class="section-head"><div><span class="tape">Keep reading</span><h2>More articles</h2></div></div>
  <div class="blog-grid">{others}</div>
</div></section>'''
    return body


def contact(root):
    c = COMPANY
    opts = "".join(f'<option value="{p["slug"]}">{p["name"]}</option>' for p in PRODUCTS)
    phone2 = f'<br><a href="tel:{c["phone_2"].replace(" ", "")}">{c["phone_2"]}</a>' if c["phone_2"] else ""
    return page_hero(root, [("Contact", None)], "Get in touch", "Let's talk packaging.",
                     "Send us an enquiry and our team will reply within one working day with pricing and options.") + f'''
<section class="section"><div class="container contact-grid">
  <div class="info-cards reveal">
    <div class="info-card"><div class="icon">{icon("factory")}</div><div><h3>Head office & factory</h3><p>{"<br>".join(c["address_lines"])}</p></div></div>
    <div class="info-card"><div class="icon">{icon("phone")}</div><div><h3>Call us</h3><p><a href="tel:{c["phone_tel"]}">{c["phone"]}</a>{phone2}</p></div></div>
    <div class="info-card"><div class="icon">{icon("mail")}</div><div><h3>Email us</h3><p><a href="mailto:{c["email"]}">{c["email"]}</a></p></div></div>
    <div class="info-card"><div class="icon">{icon("clock")}</div><div><h3>Working hours</h3><p>{c["hours"]}<br>Sunday closed</p></div></div>
  </div>

  <div class="form-card reveal">
    <form id="enquiry-form" novalidate>
      <h2>Send us an enquiry</h2>
      <p>Fields marked <span style="color:var(--tomato)">*</span> are required.</p>
      <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
      <div class="form-grid">
        <div class="field"><label for="name">Full name <i>*</i></label><input id="name" name="name" type="text" autocomplete="name"><div class="err"></div></div>
        <div class="field"><label for="company">Company</label><input id="company" name="company" type="text" autocomplete="organization"></div>
        <div class="field"><label for="email">Email <i>*</i></label><input id="email" name="email" type="email" autocomplete="email"><div class="err"></div></div>
        <div class="field"><label for="phone">Phone <i>*</i></label><input id="phone" name="phone" type="tel" autocomplete="tel" placeholder="+91"><div class="err"></div></div>
        <div class="field"><label for="product">Product of interest <i>*</i></label>
          <select id="product" name="product"><option value="">Select a product</option>{opts}<option value="custom">Custom / other packaging</option></select><div class="err"></div></div>
        <div class="field"><label for="quantity">Approx. quantity</label><input id="quantity" name="quantity" type="text" placeholder="e.g. 5,000 boxes / month"></div>
        <div class="field full"><label for="message">Message <i>*</i></label><textarea id="message" name="message" placeholder="Size (L×W×H), ply, printing, delivery location…"></textarea><div class="err"></div></div>
      </div>
      <button type="submit" class="btn btn--primary" style="margin-top:22px">Send enquiry</button>
      <p class="form-note">We'll only use your details to respond to this enquiry.</p>
    </form>
    <div class="form-success" role="status">
      <div class="tick">{icon("shield")}</div>
      <h2>Thank you!</h2>
      <p>Your enquiry is on its way. Our team will get back to you within one working day.</p>
    </div>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="container">
  <div class="map reveal"><iframe title="SB Packaging location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    src="https://maps.google.com/maps?q={c["map_query"].replace(" ", "+")}&z=14&output=embed"></iframe></div>
</div></section>'''


FAVICON = LOGO_SVG.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"')

if __name__ == "__main__":
    (OUT / "assets/img/favicon.svg").write_text(FAVICON, encoding="utf-8")
    page("index.html", "SB Packaging | Corrugated Box Manufacturer in Greater Noida since 2007",
         "SB Packaging manufactures corrugated boxes, printed cartons, corrugated rolls, sheets and fruit containers in Greater Noida, U.P. since 2007.", "Home", home)
    page("about.html", "About Us | SB Packaging, Greater Noida", "SB Packaging: corrugated packaging manufacturer in Greater Noida since 2007.", "About", about)
    page("products.html", "Products | SB Packaging", "Corrugated boxes, printed boxes, corrugated rolls, sheets and fruit containers.", "Products", products)
    for i, p in enumerate(PRODUCTS):
        page(f"products/{p['slug']}.html", f"{p['name']} Manufacturer in Greater Noida | SB Packaging", p["short"], "Products", product_page(p, i))
    page("why-us.html", "Why Choose Us | SB Packaging", "15 reasons to choose SB Packaging for corrugated packaging.", "Why Us", why_us)
    page("blog.html", "Blog | SB Packaging", "Guides and insights on corrugated packaging.", "Blog", blog)
    for b in BLOG:
        page(f"blog/{b['slug']}.html", f"{b['title']} | SB Packaging", b["excerpt"], "Blog", article(b))
    page("contact.html", "Contact Us | SB Packaging, Greater Noida", "Contact SB Packaging for corrugated packaging quotes.", "Contact", contact)
