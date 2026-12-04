#!/usr/bin/env python3
"""blogs_more.py: ten extra Serenia guides (floor-plan room sizes, amenity guides, price per sq ft, EMI examples, township living).

Usage:  python3 scripts/blogs_more.py [site_root]    then    python3 scripts/retrofit.py [site_root]

Every page is cloned from a real Serenia guide (same layout, header, footer, enquiry popup) and gets the full set of SEO parts:
title <= 60 and description <= 160, one H1, canonical, Open Graph and Twitter tags with its own 1200x630 share image and alt,
keywords meta, BlogPosting + BreadcrumbList JSON-LD, featured image first in the article, alt text with the project name,
contents list, key takeaways, related guides, previous/next, soft call to action, "how we compiled this guide" note,
Google Maps links, hub cards, HTML site map entries and inbound links from the existing project pages.

Facts come only from the site itself and from the architect's plan drawings in images/plans/ (room sizes, carpet, balcony,
total and sale area). Arithmetic is labelled as ours. Anything unknown is framed as a question to ask.
"""
import os, re, sys, json, html
from urllib.parse import quote
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
DOMAIN = "https://sereniakiwale.com"
PUB = "2026-12-04"
BRAND = "Serenia by House of Jets"
RM = "../../../"
TEMPLATE = "blog/locality/hospitals-near-kiwale/index.html"
MAPS = lambda q: "https://www.google.com/maps/search/?api=1&query=" + quote(q).replace("%20", "+")
DIRS = lambda q: "https://www.google.com/maps/dir/?api=1&origin=Mukai+Chowk+Kiwale+Pune&destination=" + quote(q).replace("%20", "+")


def rd(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()
def wr(p, t):
    full = os.path.join(ROOT, p); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(t)
def esc(s): return html.escape(s, quote=True)
def li(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def inr(v): return f"₹{v / 1e7:.2f} Cr" if v >= 1e7 else f"₹{v / 1e5:.2f} Lakh"


def emi(p, rate, years):
    r = rate / 1200.0; n = years * 12
    return round(p * r * (1 + r) ** n / ((1 + r) ** n - 1))


# ------------------------------------------------------------------ hero photos
PHOTOS = {
    "podium": ("podium-garden", "Landscaped podium garden at Serenia, Kiwale", 1600, 1510),
    "aerial": ("aerial-view", "Aerial view of the Serenia township and the road beside it, Kiwale", 1600, 873),
    "tower": ("tower-garden-view", "Children's play area and towers at Serenia, Kiwale", 1198, 1280),
}

# ------------------------------------------------------------------ plan data, read from the architect's drawings (images/plans)
def ft(s):
    m = re.match(r"(\d+)'(\d+)", s); return int(m.group(1)) + int(m.group(2)) / 12
PLANS = {
    "746": dict(file="2bhk-746-compact", kind="2 BHK", carpet=674, bal=72, total=746, sale=1044, marks="16'9\" and 15'6\"",
                rooms=[("Bedroom 1", "10'0\"", "10'0\"", "3.05 × 3.05 m"), ("Bedroom 2", "11'0\"", "12'0\"", "3.35 × 3.65 m"), ("Toilet 1 (and 2)", "7'6\"", "4'11\"", "2.275 × 1.50 m"),
                       ("Kitchen", "8'1\"", "7'5\"", "2.475 × 2.26 m"), ("Entrance lobby", "4'4\"", "5'4\"", "1.325 × 1.625 m"), ("Balcony", "10'0\"", "5'0\"", "3.05 × 1.50 m")]),
    "749": dict(file="2bhk-749-compact", kind="2 BHK", carpet=677, bal=72, total=749, sale=1049, marks="17'0\" and 15'6\"",
                rooms=[("Bedroom 1", "10'0\"", "10'0\"", "3.05 × 3.05 m"), ("Bedroom 2", "11'0\"", "12'0\"", "3.35 × 3.65 m"), ("Toilet 1 (and 2)", "7'6\"", "4'11\"", "2.275 × 1.50 m"),
                       ("Kitchen", "8'1\"", "7'5\"", "2.475 × 2.26 m"), ("Entrance lobby", "4'7\"", "5'4\"", "1.40 × 1.625 m"), ("Balcony", "10'0\"", "5'0\"", "3.05 × 1.50 m")]),
    "750": dict(file="2bhk-750-compact", kind="2 BHK", carpet=678, bal=72, total=750, sale=1050, marks="18'11\" and 15'6\"",
                rooms=[("Bedroom 1", "10'0\"", "10'0\"", "3.05 × 3.05 m"), ("Bedroom 2", "11'0\"", "12'0\"", "3.35 × 3.65 m"), ("Toilet 1 (and 2)", "7'6\"", "4'11\"", "2.275 × 1.50 m"),
                       ("Kitchen", "8'1\"", "7'5\"", "2.475 × 2.26 m"), ("Entrance lobby", "4'6\"", "5'4\"", "1.375 × 1.625 m"), ("Balcony", "10'0\"", "5'0\"", "3.05 × 1.50 m")]),
    "1036": dict(file="3bhk-1036-compact", kind="3 BHK", carpet=956, bal=80, total=1036, sale=1450, marks="18'6\" and 16'0\"",
                 rooms=[("Bedroom 1", "11'6\"", "10'0\"", "3.50 × 3.05 m"), ("Bedroom 2", "11'6\"", "10'0\"", "3.50 × 3.05 m"), ("Bedroom 3", "11'10\"", "11'4\"", "3.61 × 3.445 m"),
                        ("Living", "16'0\"", "11'0\"", "4.80 × 3.30 m"), ("Kitchen", "8'6\"", "9'0\"", "2.60 × 2.75 m"), ("Toilet 2", "7'9\"", "4'11\"", "2.35 × 1.50 m"),
                        ("Toilet 1", "5'0\"", "8'1\"", "1.50 × 2.40 m"), ("Toilet 3", "8'0\"", "4'11\"", "2.45 × 1.50 m"), ("Balcony", "5'0\"", "11'0\"", "1.50 × 3.35 m"), ("Entrance lobby", "4'0\"", "5'2\"", "1.18 × 1.58 m")]),
    "1038": dict(file="3bhk-1038-compact", kind="3 BHK", carpet=958, bal=80, total=1038, sale=1453, marks="18'6\" and 16'0\"",
                 rooms=[("Bedroom 1", "11'6\"", "10'0\"", "3.50 × 3.05 m"), ("Bedroom 2", "11'6\"", "10'0\"", "3.50 × 3.05 m"), ("Bedroom 3", "11'10\"", "11'4\"", "3.61 × 3.445 m"),
                        ("Living", "16'0\"", "11'0\"", "4.88 × 3.35 m"), ("Kitchen", "7'11\"", "9'0\"", "2.425 × 2.75 m"), ("Toilet 2", "7'9\"", "4'11\"", "2.35 × 1.50 m"),
                        ("Toilet 1", "5'0\"", "8'1\"", "1.50 × 2.40 m"), ("Toilet 3", "8'0\"", "4'11\"", "2.45 × 1.50 m"), ("Balcony", "5'0\"", "11'0\"", "1.50 × 3.35 m"), ("Entrance lobby", "4'0\"", "5'2\"", "1.18 × 1.58 m")]),
    "1042": dict(file="3bhk-1042-compact", kind="3 BHK", carpet=962, bal=80, total=1042, sale=1459, marks="18'6\" and 16'0\"",
                 rooms=[("Bedroom 1", "11'6\"", "10'0\"", "3.50 × 3.05 m"), ("Bedroom 2", "11'6\"", "10'0\"", "3.50 × 3.05 m"), ("Bedroom 3", "11'10\"", "11'4\"", "3.61 × 3.445 m"),
                        ("Living", "16'0\"", "11'0\"", "4.88 × 3.33 m"), ("Kitchen", "7'11\"", "9'0\"", "2.425 × 2.75 m"), ("Toilet 2", "7'9\"", "4'11\"", "2.35 × 1.50 m"),
                        ("Toilet 1", "5'0\"", "8'1\"", "1.50 × 2.40 m"), ("Toilet 3", "8'0\"", "4'11\"", "2.45 × 1.50 m"), ("Balcony", "5'0\"", "11'0\"", "1.50 × 3.35 m"), ("Entrance lobby", "4'0\"", "5'2\"", "1.18 × 1.58 m")]),
}


def plan_fig(k):
    p = PLANS[k]
    f = p["file"]
    alt = f"{p['kind']} {p['total']:,} sq ft floor plan, Serenia by House of Jets, Kiwale"
    return (f'<figure class="plan"><img src="{RM}images/plans/{f}.webp" srcset="{RM}images/plans/{f}-800.webp 800w, {RM}images/plans/{f}.webp 1280w" sizes="(min-width:900px) 640px, 92vw" '
            f'width="1280" height="716" loading="lazy" decoding="async" alt="{esc(alt)}"><figcaption>{p["kind"]}, {p["total"]:,} sq ft (carpet {p["carpet"]}, balcony {p["bal"]})</figcaption></figure>')


def room_table(k):
    p = PLANS[k]
    rows = "".join(f"<tr><td>{n}</td><td>{w} × {h}</td><td>{m}</td><td>{ft(w) * ft(h):.0f} sq ft</td></tr>" for n, w, h, m in p["rooms"])
    return ('<div class="tw" tabindex="0" role="region" aria-label="Room sizes, scrolls sideways on small screens"><table class="compare"><thead><tr><th>Room</th><th>Size (ft)</th><th>Size (metres)</th><th>Area (our arithmetic)</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>")


def area_table(keys):
    rows = "".join(f"<tr><td>{PLANS[k]['total']:,} sq ft</td><td>{PLANS[k]['carpet']}</td><td>{PLANS[k]['bal']}</td><td>{PLANS[k]['total']:,}</td><td>{PLANS[k]['sale']:,}</td></tr>" for k in keys)
    return ('<div class="tw" tabindex="0" role="region" aria-label="Areas, scrolls sideways on small screens"><table class="compare"><thead><tr><th>Plan</th><th>Carpet (sq ft)</th><th>Balcony (sq ft)</th><th>Total area (sq ft)</th><th>Sale area at 40% loading (sq ft)</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>")


# ------------------------------------------------------------------ shared pieces
LINK = {
    "plans": ("../serenia-floor-plans/", "Serenia floor plans and carpet areas"),
    "price": ("../serenia-price-list/", "Serenia price list"),
    "amen": ("../serenia-amenities/", "Serenia amenities guide"),
    "overview": ("../serenia-kiwale-overview/", "Serenia project overview"),
    "rera": ("../serenia-rera-details/", "Serenia RERA details"),
    "bhk": ("../../buying-guides/2-bhk-vs-3-bhk/", "2 BHK vs 3 BHK"),
    "simplex": ("../../buying-guides/what-is-a-simplex-home/", "what a Simplex home is"),
    "eoi": ("../../buying-guides/what-is-eoi-in-real-estate/", "what EOI means"),
    "loc": ("../../locality/kiwale-locality-overview/", "Kiwale locality overview"),
    "emi": ("../../../home-loan-emi-calculator/", "home loan EMI calculator"),
    "cost": ("../../../total-flat-cost-calculator/", "total flat cost calculator"),
    "carpet": ("../../../carpet-area-vs-built-up-vs-super-built-up/", "carpet area vs built-up vs super built-up"),
}
CUR = {"folder": "blog/serenia"}
SERENIA_KEYS = ("plans", "price", "amen", "overview", "rera")
def L(key, text=None):
    href, t = LINK[key]
    if key in SERENIA_KEYS and CUR["folder"] != "blog/serenia":
        href = href.replace("../", "../../serenia/", 1)
    return f'<a href="{href}">{text or t}</a>'

MAP_LINE = (f'<a href="{MAPS("Serenia House of Jets Kiwale Pune")}" target="_blank" rel="noopener">Serenia on Google Maps</a> and '
            f'<a href="{DIRS("Serenia House of Jets Kiwale Pune")}" target="_blank" rel="noopener">directions from Mukai Chowk</a>')


def compiled(extra=""):
    return (f'<p><strong>How we compiled this guide:</strong> {extra}Figures come from Serenia\'s current price sheet, the architect\'s plan drawings and the amenity list on this site, and are indicative and subject to change as per approvals. '
            f'Arithmetic marked "our arithmetic" is ours. Use {MAP_LINE} to check the route yourself, and confirm every detail in writing with the relationship manager before you pay any token.</p>')


# ------------------------------------------------------------------ the guides
G = []   # list of dicts


def guide(**k):
    G.append(k)


# ---- 1. 2 BHK plans
guide(slug="serenia-2-bhk-floor-plans-room-sizes", folder="blog/serenia", cat="Floor plans", tag="plans", photo="tower",
      title="Serenia 2 BHK Floor Plans: Room Sizes, 746–750 sq ft",
      desc="Serenia Kiwale 2 BHK plans of 746, 749 and 750 sq ft: room sizes, balcony, carpet and sale area from the architect's drawings, and what to check.",
      h1="2 BHK floor plans and room sizes, 746 to 750 sq ft",
      dek="Three 2 BHK plans by Abhikalpan Architects & Planners, with room sizes, carpet and balcony areas, and what to check.",
      takeaways=["Three 2 BHK plans: 746, 749 and 750 sq ft total area, with 674, 677 and 678 sq ft carpet.",
                 "Every plan has two bedrooms of 10'0\" × 10'0\" and 11'0\" × 12'0\" and two toilets of 7'6\" × 4'11\".",
                 "The balcony is 72 sq ft in each plan and is part of the total area, not the carpet area.",
                 "The three plans differ mainly in the living and dining space and the entrance lobby."],
      related=["plans", "price"], prev="plans", nxt="price",
      body=lambda: (
          "<p>Serenia by House of Jets in Kiwale offers three 2 BHK plans, all drawn by Abhikalpan Architects & Planners, Pune. They look alike at first glance, so this guide reads the drawings room by room: sizes, balcony, toilets, kitchen and the way the rooms are arranged. It also shows which area figure is which, because the plans carry four different ones.</p>"
          '<h2 id="the-three-plans">The three 2 BHK plans</h2>' + plan_fig("746") + plan_fig("749") + plan_fig("750")
          + '<h2 id="areas">What each area figure means</h2>' + area_table(["746", "749", "750"])
          + "<p>Each drawing prints four areas. Carpet area is the usable area inside the home. Balcony area is the open balcony, which is added to give the total area. The drawings also print a sale area at 40% loading, which is the total area multiplied by 1.4 (our arithmetic: 746 × 1.4 is about 1,044). For comparing homes across projects, carpet area is the fairest figure; read " + L("carpet") + " if the terms are new to you.</p>"
          '<h2 id="room-sizes">Room sizes in the 746 sq ft plan</h2>' + room_table("746")
          + "<p>The 749 and 750 sq ft plans use the same bedroom, toilet, kitchen and balcony sizes. The two bedrooms measure 10'0\" × 10'0\" and 11'0\" × 12'0\", which is 100 and 132 sq ft by our arithmetic. A double bed with side tables fits the larger bedroom comfortably; the smaller one suits a child's room, a guest room or a study.</p>"
          '<h2 id="what-differs">What differs between the three plans</h2>'
          + li(["<strong>Living and dining:</strong> the 746 sq ft drawing marks 16'9\" along the living and dining run, the 749 sq ft marks 17'0\" and the 750 sq ft marks 18'11\". All three mark 15'6\" in the other direction.",
                "<strong>Entrance lobby:</strong> 4'4\" × 5'4\" in the 746 plan, 4'7\" × 5'4\" in the 749 plan and 4'6\" × 5'4\" in the 750 plan.",
                "<strong>Layout:</strong> the rooms are arranged differently in each plan, so the position of the entrance, balcony and toilets changes even though the sizes match.",
                "<strong>Carpet area:</strong> 674, 677 and 678 sq ft, a spread of only 4 sq ft."])
          + '<h2 id="what-to-check">What to check on a 2 BHK plan</h2>'
          + li(["Whether the larger bedroom has a clear wall for the bed and wardrobe, and where the door swings.",
                "Where the two toilets open: one toilet off the passage is more convenient for guests.",
                "Where the kitchen sits against the entrance, and whether the small dry balcony beside it can take a washing machine or utility use.",
                "The service area marked AC ODU on the drawing, which is where the outdoor air-conditioner units go, so check that your plan gives you one.",
                "Which tower and floor each plan sits on. The key plan on each drawing shows the wing, and the relationship manager can confirm the exact flat."])
          + '<h2 id="price-and-parking">Price and parking</h2>'
          + f"<p>The indicative all-inclusive package for the 2 BHK is about ₹95 lakh to ₹1 crore with 1 covered parking. Prices are not published plan by plan, so ask which plan a quoted price belongs to. See the {L('price')} and the {L('emi')} to test your budget.</p>"
          + "<p>For the 3 BHK plans, read " + f'<a href="../serenia-3-bhk-floor-plans-room-sizes/">3 BHK floor plans and room sizes</a>, and for the choice between sizes see {L("bhk")}.</p>' + compiled()))

# ---- 2. 3 BHK plans
guide(slug="serenia-3-bhk-floor-plans-room-sizes", folder="blog/serenia", cat="Floor plans", tag="plans", photo="tower",
      title="Serenia 3 BHK Floor Plans: Room Sizes, 1,036–1,042 sq ft",
      desc="Serenia Kiwale 3 BHK plans of 1,036, 1,038 and 1,042 sq ft: room sizes, three toilets, balcony and carpet areas from the architect's drawings.",
      h1="3 BHK floor plans and room sizes, 1,036 to 1,042 sq ft",
      dek="Three 3 BHK plans by Abhikalpan Architects & Planners, with bedroom, kitchen and toilet sizes and what changes between them.",
      takeaways=["Three 3 BHK plans: 1,036, 1,038 and 1,042 sq ft total area, with 956, 958 and 962 sq ft carpet.",
                 "Each plan has three bedrooms (11'6\" × 10'0\" twice and 11'10\" × 11'4\") and three toilets.",
                 "The balcony is 80 sq ft in each plan and is counted in the total area.",
                 "The kitchen is 8'6\" × 9'0\" in the 1,036 sq ft plan and 7'11\" × 9'0\" in the other two."],
      related=["plans", "bhk"], prev="serenia-2-bhk-floor-plans-room-sizes", nxt="serenia-which-floor-plan-to-choose",
      body=lambda: (
          "<p>The 3 BHK at Serenia, Kiwale comes in three plans, drawn by Abhikalpan Architects & Planners, Pune. Each has three bedrooms, three toilets, a living room with a balcony and a kitchen with a dry balcony. The plans are close in size, so the details below show where they differ and what to look at when you visit.</p>"
          '<h2 id="the-three-plans">The three 3 BHK plans</h2>' + plan_fig("1036") + plan_fig("1038") + plan_fig("1042")
          + '<h2 id="areas">Carpet, balcony and total area</h2>' + area_table(["1036", "1038", "1042"])
          + "<p>The total area includes the open balcony, so the usable carpet area is 956, 958 and 962 sq ft. The drawings also print a sale area at 40% loading (1,450, 1,453 and 1,459 sq ft), which is the total area multiplied by 1.4. Compare projects on carpet area, and read " + L("carpet") + " for how the terms differ.</p>"
          '<h2 id="room-sizes">Room sizes in the 1,038 sq ft plan</h2>' + room_table("1038")
          + "<p>The three bedrooms are 115, 115 and 134 sq ft by our arithmetic, so one is a little larger than the other two. The three toilets are different sizes: one is 5'0\" × 8'1\", one is 8'0\" × 4'11\" and one is 7'9\" × 4'11\". Check which toilet serves which bedroom on the plan of your flat.</p>"
          '<h2 id="what-differs">What differs between the three plans</h2>'
          + li(["<strong>Kitchen:</strong> 8'6\" × 9'0\" in the 1,036 sq ft plan, 7'11\" × 9'0\" in the 1,038 and 1,042 sq ft plans.",
                "<strong>Living room:</strong> 16'0\" × 11'0\" in all three, drawn at 4.80 × 3.30 m, 4.88 × 3.35 m and 4.88 × 3.33 m.",
                "<strong>Carpet area:</strong> 956, 958 and 962 sq ft, a spread of 6 sq ft.",
                "<strong>Position in the tower:</strong> each drawing's key plan shows a different wing of the floor."])
          + '<h2 id="what-to-check">What to check on a 3 BHK plan</h2>'
          + li(["How the three bedrooms open off the passage, and whether the largest is where you want the main bedroom.",
                "Whether the 5'0\" × 11'0\" balcony opens off the living room only or also reaches a bedroom.",
                "Where the dry balcony beside the kitchen sits, and whether it can take a washing machine.",
                "The AC ODU service area marked on each drawing, so outdoor air-conditioner units are planned for.",
                "Two covered parking spaces come with the 3 BHK package. Confirm their location and whether they are fixed."])
          + '<h2 id="price">Price and next steps</h2>'
          + f"<p>The indicative all-inclusive package for the 3 BHK is about ₹1.35 to ₹1.40 crore. See the {L('price')} for the full table, compare with the 2 BHK in " + '<a href="../serenia-2-bhk-floor-plans-room-sizes/">2 BHK floor plans and room sizes</a>, or look at ' + L("simplex") + " if you want more bedrooms.</p>" + compiled()))

# ---- 3. choosing between plans
guide(slug="serenia-which-floor-plan-to-choose", folder="blog/serenia", cat="Floor plans", tag="plans", photo="tower",
      title="Which Serenia Floor Plan to Choose: A Buyer's Checklist",
      desc="How to choose between Serenia's six near-identical 2 BHK and 3 BHK plans: what really differs, a room-by-room checklist and questions for sales.",
      h1="how to choose between the six floor plans",
      dek="The 2 BHK and 3 BHK plans differ by only a few square feet. Here is what actually separates them and how to decide.",
      takeaways=["The two 2 BHK carpet areas differ by only 4 sq ft; the 3 BHK plans by 6 sq ft.",
                 "Room sizes match; the entrance lobby, living run and kitchen change.",
                 "Pick by layout, tower, floor and parking rather than by the area label.",
                 "Ask which plan each quoted price belongs to."],
      related=["plans", "price"], prev="serenia-3-bhk-floor-plans-room-sizes", nxt="serenia-swimming-pool-and-gym",
      body=lambda: (
          "<p>Serenia lists six standard plans: three 2 BHK and three 3 BHK. Because the areas are so close, the number in the name is a poor guide to which one is right for you. This page puts the differences side by side and turns them into a checklist you can carry on a site visit. The room-by-room details are in " + '<a href="../serenia-2-bhk-floor-plans-room-sizes/">2 BHK floor plans</a> and <a href="../serenia-3-bhk-floor-plans-room-sizes/">3 BHK floor plans</a>.</p>'
          '<h2 id="side-by-side">The six plans side by side</h2>' + area_table(["746", "749", "750", "1036", "1038", "1042"])
          + "<p>Within each type the carpet area moves by a few square feet, which is less than one large wardrobe. Between the types the step is large: the 3 BHK has about 280 more sq ft of carpet area than the 2 BHK and a third bedroom, a third toilet and a larger balcony.</p>"
          '<h2 id="what-really-differs">What really differs inside a type</h2>'
          + li(["<strong>2 BHK:</strong> the living and dining run is drawn at 16'9\", 17'0\" or 18'11\", and the entrance lobby at 4'4\", 4'7\" or 4'6\" wide. Bedroom, toilet, kitchen and balcony sizes are identical.",
                "<strong>3 BHK:</strong> the kitchen is 8'6\" × 9'0\" in one plan and 7'11\" × 9'0\" in the other two, and the living room is drawn marginally wider in two plans.",
                "<strong>Position:</strong> the key plan on each drawing marks a different wing of the typical floor, so the outlook, noise and light can differ."])
          + '<h2 id="how-to-choose">How to choose</h2>'
          + li(["<strong>Start with the budget.</strong> Use the " + L("emi") + " to see what an EMI of a 2 BHK or 3 BHK package costs each month.",
                "<strong>Then the layout.</strong> Trace your daily routine on the plan: door to kitchen, kitchen to dining, bedroom to toilet at night.",
                "<strong>Then the tower and floor.</strong> The same plan can sit on a low floor facing a road or a high floor facing the garden.",
                "<strong>Then parking.</strong> The 2 BHK package carries 1 covered parking and the 3 BHK carries 2; ask where they are.",
                "<strong>Finally the paperwork.</strong> Ask for the plan of the exact flat, with its number, and keep a copy."])
          + '<h2 id="questions">Questions for the sales team</h2>'
          + li(["Which plan does each price in the price sheet belong to?",
                "Can I see the plan of the exact flat I am considering, with its flat number and floor?",
                "Is the area quoted to me carpet area, total area with balcony, or sale area at 40% loading?",
                "Which wing of the tower does this plan sit in, and what does it face?"])
          + f"<p>For the full package table see the {L('price')}, and for the wider choice between sizes read {L('bhk')}.</p>" + compiled()))

# ---- 4. pool and gym
guide(slug="serenia-swimming-pool-and-gym", folder="blog/serenia", cat="Amenities", tag="amenities", photo="podium",
      title="Swimming Pool, Gym and Fitness Amenities at Serenia",
      desc="Serenia Kiwale's swimming pool and sundeck, gym, yoga and meditation zone, jogging track and indoor games room: what is listed and what to ask.",
      h1="swimming pool, gym and fitness amenities",
      dek="The fitness side of Serenia's 18 amenities: pool, gym, yoga zone, jogging track and games room, and what to ask about each.",
      takeaways=["Serenia lists a swimming pool and sundeck, a gym, a yoga and meditation zone, a jogging and walking track and an indoor games room.",
                 "The township has 1,800 residences, so capacity, timings and booking rules matter.",
                 "Ask what is ready at possession and whether any facility carries a fee.",
                 "Pool, gym and track together are the amenities most households use weekly."],
      related=["amen", "overview"], prev="serenia-which-floor-plan-to-choose", nxt="serenia-clubhouse-party-hall-and-coworking",
      body=lambda: (
          "<p>A fitness amenity is only useful if you can use it when you want to. Serenia by House of Jets lists five of them among its 18 amenities, in a 10-acre township of 9 towers and 1,800 residences. This guide takes each one in turn and says what to look for, because the list on a brochure never tells you how a facility behaves on a Saturday morning.</p>"
          '<h2 id="whats-listed">What is listed</h2>' + li(["Swimming pool and sundeck", "Fully equipped gymnasium", "Yoga and meditation zone", "Jogging and walking track", "Indoor games room"])
          + "<p>The full list of 18 amenities is in the " + L("amen") + ".</p>"
          '<h2 id="swimming-pool">Swimming pool and sundeck</h2>'
          "<p>The listing names a pool and a sundeck but gives no size, depth or timings. Ask for the pool dimensions and whether there is a shallow section or a separate area for children, whether the pool is heated, and how it is cleaned. Ask about lifeguard arrangements, because that is a safety question and not a convenience.</p>"
          '<h2 id="gymnasium">Gymnasium</h2>'
          "<p>\"Fully equipped\" means different things in different projects. Ask for the equipment list, the number of cardio machines, whether a trainer is on staff and the opening hours. A gym that opens at 6 am and closes at 10 pm serves a working household; one that closes at 8 pm may not.</p>"
          '<h2 id="yoga-and-track">Yoga zone and jogging track</h2>'
          "<p>The yoga and meditation zone and the jogging and walking track are the low-cost fitness amenities. Ask how long the track is, whether it is on the podium or at ground level, whether it is lit for early mornings and evenings, and whether it is shared with cyclists or children's play areas.</p>"
          '<h2 id="games-room">Indoor games room</h2>'
          "<p>Ask what the room holds, such as table tennis or carrom, and whether it is bookable. A games room that is always full is no use to a family of four.</p>"
          '<h2 id="a-typical-week">Testing it against a typical week</h2>'
          "<p>Write down when you would really use each facility: gym before work, pool on weekend mornings, track at dusk, games room after school. Then ask how many people the facility holds at once and what the busiest hour looks like at a project of this size. If your hours are everyone's hours, ask whether there is a booking system or time slots. A facility that is empty at noon and crowded at 7 pm is common, and it is worth knowing before you pay for it in maintenance.</p>"
          '<h2 id="capacity">Capacity in a large township</h2>'
          "<p>With 1,800 homes sharing the amenities, the question of time slots is real. By our arithmetic, an average of 200 homes per tower share each facility if all nine towers use the same one. Ask whether facilities are shared across all towers or split by tower, and whether any carry a membership fee.</p>"
          '<h2 id="questions">Questions to ask before you book</h2>'
          + li(["Which of these facilities will be ready at possession, and which come later?",
                "Are club and maintenance charges included in the package? See the " + L("price") + ".",
                "How far is each facility from the tower you are considering? Check the " + L("plans") + " and the key plan.",
                "Who operates and staffs the pool and gym after handover?"])
          + "<p>Also read the Serenia " + L("overview") + ", and see how the township sits in the area in the " + L("loc") + ".</p>" + compiled()))

# ---- 5. clubhouse, party hall, co-working
guide(slug="serenia-clubhouse-party-hall-and-coworking", folder="blog/serenia", cat="Amenities", tag="amenities", photo="podium",
      title="Clubhouse, Party Hall and Co-working Lounge at Serenia",
      desc="Serenia Kiwale's clubhouse, multipurpose party hall and co-working lounge: what the project lists, who each suits, and what to ask before you book.",
      h1="clubhouse, party hall and co-working lounge",
      dek="The indoor community spaces among Serenia's 18 amenities, and the questions that decide whether you will use them.",
      takeaways=["Serenia lists a clubhouse, a multipurpose party hall and a co-working lounge among its 18 amenities.",
                 "The co-working lounge is useful only with reliable connectivity and bookable seats.",
                 "Ask how the party hall is booked, charged and managed for noise.",
                 "Check these facilities are ready at possession, not in a later phase."],
      related=["amen", "overview"], prev="serenia-swimming-pool-and-gym", nxt="serenia-podium-garden-and-play-areas",
      body=lambda: (
          "<p>Indoor amenities decide how a township feels on a rainy day or a hot afternoon. Serenia by House of Jets, a 10-acre township in Kiwale, lists a clubhouse, a multipurpose party hall and a co-working lounge. Here is what each is for, who benefits and what to ask, so you can judge them against your own routine.</p>"
          '<h2 id="whats-listed">What is listed</h2>' + li(["Clubhouse", "Multipurpose party hall", "Co-working lounge", "Indoor games room, covered in the " + '<a href="../serenia-swimming-pool-and-gym/">fitness guide</a>'])
          + '<h2 id="clubhouse">The clubhouse</h2>'
          "<p>The listing names the clubhouse but not what it contains. Ask for the floor plan of the clubhouse, which amenities sit inside it and which are outdoors, and whether it is one building for all nine towers or several. A single large clubhouse can be far from some towers, so ask how far yours is.</p>"
          '<h2 id="party-hall">Multipurpose party hall</h2>'
          "<p>A party hall earns its keep at birthdays, festivals and family gatherings. Ask the capacity, whether it is air-conditioned, whether catering is allowed, the booking charge and the closing time. Ask also about the noise rules, because a hall in a tower complex can disturb the flats above it.</p>"
          '<h2 id="co-working">Co-working lounge</h2>'
          "<p>Many households now work from home some days, which is why a co-working lounge is a useful amenity. Its value depends on three things: seats that can be booked, a fast and stable internet connection, and a quiet space for calls. Ask how many seats, whether there is a meeting room, and whether use is free or charged by the hour.</p>"
          '<h2 id="trial">Try before you rely on it</h2>'
          "<p>Before you count the co-working lounge as your office, test it. Visit on a weekday morning, ask to try the connection on a video call, and look at the power points, the seating and the noise from the corridor. If the lounge is still being built, ask for the specification in writing: number of seats, internet provider, hours and any fee. A lounge that exists only in a render is not yet a place to work.</p>"
          '<h2 id="hosting-example">A worked example: hosting 40 guests</h2>'
          "<p>Suppose you plan a birthday for 40 guests. Check the hall capacity first, then whether the hall has a kitchen or pantry for catering, whether guests can park inside the township or must use the road, and the latest time the music may play. Check the booking charge and any deposit, and compare the total with hiring a hall outside Kiwale. If the hall is shared by 1,800 homes, ask how far ahead you must book for a festival weekend.</p>"
          '<h2 id="who-benefits">Who each suits</h2>'
          + li(["<strong>Families with children:</strong> the party hall for birthdays and the clubhouse for weekend activities.",
                "<strong>Remote workers:</strong> the co-working lounge, if seats and connectivity are dependable.",
                "<strong>Senior residents:</strong> a clubhouse close to the lifts and with seating, on a level route."])
          + '<h2 id="questions">Questions to ask</h2>'
          + li(["Are the clubhouse, party hall and co-working lounge ready at possession?",
                "What are the booking rules, deposits and charges for private events?",
                "Is use included in maintenance, or is there a membership fee? Compare with the " + L("price") + ".",
                "Who manages the clubhouse after handover, and how are rules enforced?"])
          + "<p>The wider amenity list is in the " + L("amen") + ", and the township facts are in the " + L("overview") + ".</p>" + compiled()))

# ---- 6. podium garden, play, amphitheatre
guide(slug="serenia-podium-garden-and-play-areas", folder="blog/serenia", cat="Amenities", tag="amenities", photo="tower",
      title="Podium Garden, Play Area and Amphitheatre at Serenia",
      desc="Serenia Kiwale's landscaped podium garden, children's play area, amphitheatre seating and senior sit-out: what is listed and what to check on a visit.",
      h1="podium garden, play area and amphitheatre",
      dek="The outdoor spaces among Serenia's 18 amenities, with a checklist for families with children and for older residents.",
      takeaways=["Serenia lists a landscaped podium garden, a children's play area, amphitheatre seating and a gazebo and senior sit-out.",
                 "A podium garden is only calm if vehicles stay off it; ask about parking and traffic.",
                 "Check play-area surfaces, shade and visibility from seating.",
                 "Check paths and seating are level and close to the lifts for older residents."],
      related=["amen", "overview"], prev="serenia-clubhouse-party-hall-and-coworking", nxt="serenia-safety-ev-charging-power-backup",
      body=lambda: (
          "<p>The outdoor spaces are where children play, neighbours meet and older residents take the evening air. Serenia by House of Jets, a 10-acre township in Kiwale, shows a landscaped podium garden and a children's play area in its project images, and lists amphitheatre seating and a gazebo and senior sit-out. This guide explains what each is for and what to check when you visit.</p>"
          '<h2 id="whats-listed">What is listed</h2>' + li(["Landscaped podium garden", "Children's play area", "Amphitheatre seating", "Gazebo and senior sit-out"])
          + '<h2 id="podium-garden">Landscaped podium garden</h2>'
          "<p>A podium garden sits above the parking levels, so the car park is underneath and the garden is free of traffic. That is the idea; ask the sales team to confirm that vehicles do not cross it. Ask how deep the soil is, because trees and large planting need depth, and who maintains the planting and the irrigation.</p>"
          '<h2 id="play-area">Children\'s play area</h2>'
          "<p>Look for a soft surface under the equipment, shade for the afternoon and a clear line of sight from the seating where parents sit. Ask whether there is separate equipment for toddlers and older children, and whether the area is fenced away from the roads and the entrance.</p>"
          '<h2 id="amphitheatre">Amphitheatre seating</h2>'
          "<p>Amphitheatre seating is used for events, performances, festivals and as an informal place to sit. Ask who can book it, whether amplified sound is allowed and until what time, since sound travels in an open space.</p>"
          '<h2 id="senior-sit-out">Gazebo and senior sit-out</h2>'
          "<p>For older residents, a short, level, shaded walk to a place to sit matters more than a long list of amenities. Check the distance from the lifts, the surface of the path, the lighting at dusk and whether there is seating along the way.</p>"
          '<h2 id="seasons">Heat, rain and the evening light</h2>'
          "<p>Outdoor spaces behave differently across the year. In summer, shade decides whether a play area is usable after 4 pm. In the monsoon, drainage and non-slip surfaces decide whether the path is safe, and whether the soil stays waterlogged. After dark, lighting decides whether older residents and children can use the garden at all. Ask to see the garden at the time of day you would use it, and ask how the landscaping is watered.</p>"
          '<h2 id="visit">What to look at on a visit</h2>'
          + li(["Stand where a parent would sit and check you can see the whole play area.",
                "Walk from your tower's lift lobby to the garden, and time it.",
                "Ask what is built and what is still to come, since images show the finished design.",
                "Ask where the garden sits relative to the towers, using the key plan in the " + L("plans") + "."])
          + '<h2 id="questions">Questions to ask</h2>'
          + li(["Are the garden and play area ready at possession?", "Who maintains the landscaping, and is it in the maintenance charge? See the " + L("price") + ".",
                "Are there restrictions on use of the amphitheatre, such as timings and booking?"])
          + "<p>The wider list is in the " + L("amen") + ", and the area is covered in the " + L("loc") + ".</p>" + compiled()))

# ---- 7. safety, EV, power backup
guide(slug="serenia-safety-ev-charging-power-backup", folder="blog/serenia", cat="Amenities", tag="amenities", photo="aerial",
      title="Safety, EV Charging and Power Backup at Serenia Kiwale",
      desc="Serenia Kiwale lists 24x7 security and CCTV, EV charging points, common-area power backup, high-speed lifts and rainwater harvesting: what to ask about each.",
      h1="security, EV charging, power backup and lifts",
      dek="The less visible amenities that shape daily life at Serenia: security, lifts, EV charging, power backup and water.",
      takeaways=["Serenia lists 24x7 security and CCTV, high-speed lifts, EV charging points, common-area power backup and rainwater harvesting.",
                 "Power backup is listed for common areas, so ask about backup inside homes.",
                 "Ask how many EV charging points there are and how charging is billed.",
                 "Ask how many lifts serve each tower, especially the tallest, C Tower."],
      related=["amen", "overview"], prev="serenia-podium-garden-and-play-areas", nxt="serenia-price-per-sq-ft-explained",
      body=lambda: (
          "<p>Pools and gardens get the pictures, but security, lifts, power and water decide how a home works on an ordinary day. Serenia by House of Jets in Kiwale lists several of these among its 18 amenities. This guide goes through each and says what to ask, because each one has a cost, a limit or a rule that a brochure line does not show.</p>"
          '<h2 id="whats-listed">What is listed</h2>' + li(["Grand entrance lobby", "High-speed lifts", "24x7 security and CCTV", "EV charging points", "Power backup (common areas)", "Rainwater harvesting"])
          + '<h2 id="security">24x7 security and CCTV</h2>'
          "<p>Ask how many guards are on duty, how visitors are verified, who monitors the cameras and how long recordings are kept. Ask where cameras are placed: gates, lift lobbies, parking levels and the podium garden are the common places. A township of 1,800 residences has many entrances for people, vehicles and deliveries, so the visitor process matters more than the camera count.</p>"
          '<h2 id="lifts">High-speed lifts</h2>'
          "<p>Ask how many lifts serve each tower, how many are service lifts, and what the waiting time is likely to be at peak hours. This matters most in the tallest tower, C Tower, which the project describes as the tallest in Kiwale and which holds the Simplex homes. Ask also whether there is a lift backup during power cuts.</p>"
          '<h2 id="ev-charging">EV charging points</h2>'
          "<p>Charging points are a growing need. Ask how many points there are, whether they are at the parking space or in a shared area, the type of charger, how charging is metered and billed, and whether you can install your own charger at a covered parking space.</p>"
          '<h2 id="power-backup">Power backup for common areas</h2>'
          "<p>The listing says backup is for common areas. That normally means lifts, lights and pumps, not your home. If you want backup inside your flat, ask whether the project offers a paid connection and what the charge is per kVA. Ask what happens to the clubhouse and amenities during a cut.</p>"
          '<h2 id="rainwater">Rainwater harvesting</h2>'
          "<p>Harvesting stores or recharges rainwater. Ask how the harvested water is used, whether it is for the garden or for recharge, and who maintains the system.</p>"
          '<h2 id="site-visit-test">A five-minute test on a site visit</h2>'
          + li(["Stand at the main gate for five minutes and watch how visitors, delivery riders and cars are handled.", "Count the lifts in the tower lobby you would use and note whether a service lift is separate.",
                "Ask to see a CCTV monitoring room or control point.", "Ask where the EV charging points are and whether any are in use.", "Ask what happens to the lifts and the pumps when the power goes."])
          + '<h2 id="questions">Questions to ask before you book</h2>'
          + li(["Which of these are in place at possession, and which are phased?", "Are security, lifts and EV charging included in maintenance? See the " + L("price") + ".",
                "Is there a separate charge for EV charging or backup?", "What is the maintenance deposit and the monthly rate?"])
          + "<p>For the full list see the " + L("amen") + ", and for the registration number and checks see " + L("rera") + ".</p>" + compiled()))

# ---- 8. price per sq ft
CARPET_MID = {"2": 676, "3": 959}
TOTAL_MID = {"2": 748, "3": 1039}
SALE_MID = {"2": 1047, "3": 1454}
PRICE_MID = {"2": 9750000, "3": 13750000}
def psf(t, b):
    return f"₹{round(PRICE_MID[t] / b[t], -1):,.0f}"
guide(slug="serenia-price-per-sq-ft-explained", folder="blog/buying-guides", cat="Costs", tag="finance", photo="tower",
      title="Serenia Price per Sq Ft: Carpet, Total and Sale Area",
      desc="What Serenia Kiwale's price per sq ft looks like on carpet, total and sale area (40% loading), with our arithmetic and how to compare projects fairly.",
      h1="price per sq ft on carpet, total and sale area",
      dek="The same price gives three different rates per sq ft. Here is how to read them and how to compare projects on a fair basis.",
      takeaways=["Each Serenia plan drawing prints carpet, balcony, total and sale area (at 40% loading).",
                 "The sale area is the total area multiplied by 1.4, so a rate quoted on it looks much lower.",
                 "On carpet area, the midpoint of each package works out at roughly ₹14,300 to ₹14,400 per sq ft (our arithmetic).",
                 "Compare projects on carpet area and on the total payable."],
      related=["price", "plans"], prev="serenia-safety-ev-charging-power-backup", nxt="serenia-home-loan-emi-examples",
      body=lambda: (
          "<p>The number that surprises most buyers is the price per square foot, because it changes by a third depending on which area you divide by. Serenia's plan drawings print four areas for every home, and the price sheet gives an all-inclusive package. Put them together and you get three different rates. This guide shows the arithmetic and tells you which one to use.</p>"
          '<h2 id="four-areas">The four areas on every plan</h2>' + area_table(["746", "749", "750", "1036", "1038", "1042"])
          + "<p>Carpet area is the usable area inside the home. Balcony area is added to get the total area. The sale area is printed at 40% loading, which means the total area multiplied by 1.4: 746 × 1.4 is about 1,044, and 1,038 × 1.4 is about 1,453. The loading covers a share of the common areas.</p>"
          '<h2 id="rates">Three rates for the same package</h2>'
          '<div class="tw" tabindex="0" role="region" aria-label="Rates, scrolls sideways on small screens"><table class="compare"><thead><tr><th>Home</th><th>Package (midpoint)</th><th>On carpet</th><th>On total area</th><th>On sale area</th></tr></thead><tbody>'
          f"<tr><td>2 BHK</td><td>₹97.5 lakh</td><td>{psf('2', CARPET_MID)}</td><td>{psf('2', TOTAL_MID)}</td><td>{psf('2', SALE_MID)}</td></tr>"
          f"<tr><td>3 BHK</td><td>₹1.375 crore</td><td>{psf('3', CARPET_MID)}</td><td>{psf('3', TOTAL_MID)}</td><td>{psf('3', SALE_MID)}</td></tr></tbody></table></div>"
          "<p class=\"note\">Our arithmetic: the midpoint of the indicative package divided by the midpoint of the area range (carpet 676 and 959, total 748 and 1,039, sale 1,047 and 1,454 sq ft). Illustrative only; prices are not published plan by plan.</p>"
          '<h2 id="how-to-read">How to read the rates</h2>'
          + li(["The rate on sale area looks lowest because the area is the largest. It is not comparable with a project that quotes on carpet area.",
                "The package is described as all-inclusive, so the rate on it includes charges that a base rate would leave out. Ask exactly which charges are inside it.",
                "The rate on carpet area is the fairest basis for comparing projects, because carpet area is the same everywhere."])
          + '<h2 id="example">An illustrative comparison</h2>'
          "<p>Imagine two projects, both illustrative and not real. Project A quotes ₹1.50 crore all-inclusive for 900 sq ft carpet, which is about ₹16,700 per sq ft on carpet. Project B quotes ₹1.40 crore for 800 sq ft carpet, about ₹17,500 per sq ft. Project B looks cheaper in total but costs more per sq ft of usable space. If both then quote a rate on a larger sale area, the gap would look different again, which is why the carpet figure and the total payable are the two numbers to compare.</p>"
          + '<h2 id="comparing">Comparing Serenia with another project</h2>'
          + li(["Get the carpet area of the other project's home and its total payable, in writing.", "Divide each total payable by its carpet area.",
                "Add the cost of parking, maintenance deposit and registration if they are not in either package.", "Compare the specification and the amenities, not just the number."])
          + f"<p>Use the {L('cost')} to add every line, read the {L('price')}, and see {L('carpet')} for the terms.</p>" + compiled()))

# ---- 9. EMI examples
def months_to_clear(loan, rate, years, extra_yearly):
    e = emi(loan, rate, years); r_ = rate / 1200.0; bal = float(loan); m = 0
    while bal > 0 and m < 600:
        bal = bal * (1 + r_) - e; m += 1
        if m % 12 == 0: bal -= extra_yearly
    return m
def emi_table(prices, label, rate=9.0, years=20):
    rows = ""
    for p in prices:
        loan = int(p * 0.8)
        e = emi(loan, rate, years)
        rows += f"<tr><td>{inr(p)}</td><td>{inr(p - loan)}</td><td>{inr(loan)}</td><td>₹{e:,}</td><td>{inr(e * years * 12 - loan)}</td></tr>"
    return (f'<div class="tw" tabindex="0" role="region" aria-label="{label} EMI examples, scrolls sideways on small screens"><table class="compare"><thead><tr><th>Package</th><th>Down payment (20%)</th><th>Loan (80%)</th><th>EMI</th><th>Total interest</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>")
def emi_rates(p):
    loan = int(p * 0.8)
    rows = "".join(f"<tr><td>{r}%</td>" + "".join(f"<td>₹{emi(loan, r, y):,}</td>" for y in (20, 25, 30)) + "</tr>" for r in (8.5, 9.0, 9.5))
    return ('<div class="tw" tabindex="0" role="region" aria-label="EMI by rate and tenure, scrolls sideways on small screens"><table class="compare"><thead><tr><th>Rate</th><th>20 years</th><th>25 years</th><th>30 years</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>")
guide(slug="serenia-home-loan-emi-examples", folder="blog/buying-guides", cat="Costs", tag="finance", photo="aerial",
      title="Serenia Home Loan EMI Examples: 2 BHK and 3 BHK",
      desc="Worked EMI examples for Serenia Kiwale: ₹95 lakh to ₹1.4 crore packages with 20% down payment, at 8.5% to 9.5% over 20 to 30 years, with our arithmetic.",
      h1="home loan EMI examples for 2 BHK and 3 BHK",
      dek="Worked monthly instalments on Serenia's indicative packages, at three rates and three tenures, with what to check at the bank.",
      takeaways=["On an 80% loan at 9% over 20 years, a ₹95 lakh package has an EMI of about ₹68,000 (our arithmetic).",
                 "Going from 20 to 30 years lowers the EMI but raises the total interest sharply.",
                 "The package is described as all-inclusive; ask in writing exactly which charges it covers.",
                 "Your bank's rate and eligibility will differ from these examples."],
      related=["price", "emi"], prev="serenia-price-per-sq-ft-explained", nxt="serenia-township-living-what-to-ask",
      body=lambda: (
          "<p>A home loan turns a large price into a monthly number, and that number decides what you can afford. This page works through EMIs on Serenia's indicative all-inclusive packages in Kiwale, so you can see what a 2 BHK or 3 BHK costs each month before you talk to a bank. All figures are our arithmetic, shown for illustration.</p>"
          '<h2 id="assumptions">Assumptions</h2>'
          + li(["Package prices from the " + L("price") + ": 2 BHK about ₹95 lakh to ₹1 crore, 3 BHK about ₹1.35 to ₹1.40 crore.",
                "Loan of 80% of the package and a down payment of 20%.", "Interest rate 9% a year and tenure 20 years for the main table.",
                "A standard reducing-balance EMI. Banks add processing fees and may differ in rate and eligibility."])
          + '<h2 id="2-bhk">2 BHK examples</h2>' + emi_table([9500000, 10000000], "2 BHK")
          + '<h2 id="3-bhk">3 BHK examples</h2>' + emi_table([13500000, 14000000], "3 BHK")
          + '<h2 id="rates-tenures">How rate and tenure change the EMI</h2>'
          "<p>The table below uses the 80% loan on the lowest 2 BHK package, ₹95 lakh. A small change in rate moves the EMI by a few thousand rupees, and a longer tenure lowers it further.</p>" + emi_rates(9500000)
          + "<p>A longer tenure feels cheaper each month but costs far more in total, because interest runs for more years. If you can afford the shorter tenure, you pay a lot less interest.</p>"
          '<h2 id="affordability">What income this needs</h2>'
          f"<p>If your EMI should stay under about 40% of take-home pay, a ₹{emi(int(9500000 * 0.8), 9.0, 20):,} EMI needs roughly ₹{round(emi(int(9500000 * 0.8), 9.0, 20) / 0.4 / 1000):,},000 a month of take-home income (our arithmetic). On the lowest 3 BHK package the same test needs about ₹{round(emi(int(13500000 * 0.8), 9.0, 20) / 0.4 / 1000):,},000.</p>"
          '<h2 id="prepayment">What an extra payment each year does</h2>'
          f"<p>On the ₹76 lakh loan at 9% over 20 years, paying an extra ₹1 lakh once a year would clear the loan in about {months_to_clear(7600000, 9.0, 20, 100000) // 12} years and {months_to_clear(7600000, 9.0, 20, 100000) % 12} months instead of 20 (our arithmetic). Ask your bank whether part-prepayment is free on a floating-rate loan.</p>"
          '<h2 id="what-banks-check">What the bank looks at</h2>'
          "<p>A bank sizes the loan from your income, existing loans, age and credit score, and from its own valuation of the home, which can be lower than the package. If the valuation is lower, the loan is smaller and the down payment you must bring is larger. Ask the bank for an indicative eligibility figure before you pay a token, so you know the gap in advance.</p>"
          '<h2 id="before-you-borrow">Before you borrow</h2>'
          + li(["Keep the EMI under about 40% of your monthly take-home pay so other costs fit.", "Ask your bank for the sanction letter and the disbursement schedule, which for an under-construction home follows the construction stages.",
                "Ask whether the all-inclusive package includes stamp duty, registration, GST and parking, so the loan is sized correctly.",
                "Keep a cash buffer for interiors, a maintenance deposit and moving."])
          + f"<p>Try your own numbers in the {L('emi')} and add every cost in the {L('cost')}. For the sizes, read {L('plans')}.</p>"
          + compiled("Loan figures are ours and use a standard formula. ")))

# ---- 10. township living
guide(slug="serenia-township-living-what-to-ask", folder="blog/buying-guides", cat="Project", tag="project", photo="aerial",
      title="Living in a 10-Acre Township: What to Ask at Serenia",
      desc="What a 10-acre township of 9 towers and 1,800 homes means in daily life at Serenia, Kiwale, and the questions to ask about phasing, maintenance and RERA.",
      h1="living in a 10-acre township: what to ask",
      dek="Serenia is a 10-acre township with 9 towers and 1,800 residences. What that scale means, and what to ask the sales team.",
      takeaways=["Serenia is a 10-acre township with 9 towers and 1,800 residences, an average of about 180 homes per acre (our arithmetic).",
                 "C Tower is described as the tallest in Kiwale and holds the Simplex homes.",
                 "Ask about phasing, which towers are handed over first and what construction continues around you.",
                 "Verify the registration, PM1260002602794, on the MahaRERA website."],
      related=["overview", "rera"], prev="serenia-home-loan-emi-examples", nxt="price",
      body=lambda: (
          "<p>A township is a different way of living from a single building. Serenia by House of Jets in Kiwale is a 10-acre township of 9 towers and 1,800 residences, and the scale brings both benefits and questions. This guide explains the facts that follow from the numbers and lists what to ask before you commit.</p>"
          '<h2 id="the-numbers">What the numbers mean</h2>'
          + li(["10 acres is about 4.05 hectares, or roughly 435,600 sq ft (our arithmetic).", "1,800 residences on 10 acres is an average of about 180 homes per acre, and 9 towers means an average of 200 homes per tower.",
                "Scale supports a clubhouse, a co-working lounge, a podium garden and security staff, because the cost is shared by many homes.",
                "C Tower is described as the tallest tower in Kiwale and offers 2+2 and 3+3 Simplex homes on all floors. See " + L("simplex") + "."])
          + '<h2 id="phasing">Phasing and construction</h2>'
          "<p>A township of this size is usually built in stages, so some towers are finished while others are still going up. Ask which towers are handed over first, what the declared possession date for your tower is, and how construction will affect noise, dust and access for early residents. The RERA registration states the declared date; see " + L("rera") + ".</p>"
          '<h2 id="common-areas">Shared facilities</h2>'
          "<p>Shared amenities mean shared use. Ask how the facilities are timed and booked, and whether all towers use all amenities. The guides on " + '<a href="../../serenia/serenia-swimming-pool-and-gym/">pool and gym</a>, <a href="../../serenia/serenia-clubhouse-party-hall-and-coworking/">clubhouse and co-working</a> and <a href="../../serenia/serenia-podium-garden-and-play-areas/">garden and play areas</a> list what to ask about each.</p>'
          '<h2 id="maintenance">Maintenance and governance</h2>'
          + li(["What is the monthly maintenance rate per sq ft, and what does it cover?", "Is there a one-time maintenance deposit or a corpus fund?",
                "Who manages the township after handover, and when does the residents' association take over?", "How are common-area costs split between towers?"])
          + '<h2 id="location">Where it sits</h2>'
          "<p>Serenia is in Kiwale, near Mukai Chowk, at the Pune end of the Mumbai–Pune Expressway, close to Ravet, Akurdi and Dehu Road. Read the " + L("loc") + " and check routes yourself: " + MAP_LINE + ".</p>"
          '<h2 id="day-to-day">Day-to-day tests</h2>'
          "<p>Scale shows up in small things: the wait for a lift at 8 am, the time it takes to get a delivery to your door, the queue at the gate at school-run time. If you can, visit on a weekday morning and a weekend evening and watch how the entrances and lift lobbies behave. If there are completed towers, ask residents how the maintenance team responds, how quickly a repair request is handled and whether the common areas are kept clean.</p>"
          '<h2 id="verify">Verify before you pay</h2>'
          + li(["Check the MahaRERA registration number PM1260002602794 on the MahaRERA website.", "Ask for the declared possession date for your tower and the agreement draft.",
                "Ask which approvals are in place and which amenities are in the registered plan."])
          + f"<p>Then compare homes in the {L('plans')} and the {L('price')}.</p>" + compiled()))


# ------------------------------------------------------------------ cards, images, helpers
NEW = {g["slug"]: g for g in G}
EXISTING = {
    "plans": dict(slug="serenia-floor-plans", folder="blog/serenia", cat="Floor plans", title="Serenia Kiwale floor plans and carpet areas: 2 BHK and 3 BHK", dek="Unit plans by Abhikalpan Architects & Planners, with total and carpet areas for each home type.", photo="tower"),
    "price": dict(slug="serenia-price-list", folder="blog/serenia", cat="Price list", title="Serenia Kiwale price list: 2 BHK and 3 BHK all-inclusive packages", dek="Indicative all-inclusive packages for 2 BHK and 3 BHK at Serenia, Kiwale, with carpet area and parking.", photo="podium"),
    "amen": dict(slug="serenia-amenities", folder="blog/serenia", cat="Amenities", title="Serenia Kiwale amenities: pool, clubhouse, podium garden and more", dek="Amenities planned at Serenia by House of Jets, Kiwale, grouped by use.", photo="tower"),
    "overview": dict(slug="serenia-kiwale-overview", folder="blog/serenia", cat="Project overview", title="Serenia Kiwale project overview: House of Jets township in Pune", dek="Everything about Serenia in Kiwale in one place: size, towers, homes, amenities and location.", photo="aerial"),
    "rera": dict(slug="serenia-rera-details", folder="blog/serenia", cat="RERA details", title="Serenia Kiwale RERA number and developer details", dek="The MahaRERA registration number, the developer and the location, and how to check them yourself.", photo="aerial"),
    "bhk": dict(slug="2-bhk-vs-3-bhk", folder="blog/buying-guides", cat="Buying guide", title="2 BHK vs 3 BHK: which is right for you", dek="Space, budget, parking and resale compared, with real numbers from Serenia, Kiwale.", photo="podium"),
    "emi": dict(slug="home-loan-emi-calculator", folder=None, cat="Calculator", title="Home loan EMI calculator", dek="", photo="aerial"),
}


def ref(key):
    if key in EXISTING:
        return EXISTING[key]
    return NEW[key]


def words(s):
    return len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).split())


def minutes(body):
    return max(2, round(words(body) / 200))


def card(g, pre, mins):
    ph = PHOTOS[g["photo"]]
    return (f'<a class="gcard rv" href="{pre}{g["folder"]}/{g["slug"]}/" data-title="{esc(g["title"])}" data-tags="{g.get("tag", "project")}"><div class="im">'
            f'<img src="{pre}images/{ph[0]}-800.webp" width="800" height="500" loading="lazy" decoding="async" alt="{esc(ph[1])}"></div>'
            f'<div class="tx"><small>{g["cat"]}</small><h3>{esc(g["title"])}</h3><p>{esc(g.get("dek", ""))}</p>'
            f'<div class="ft"><span>{mins} min read</span><em>Read guide →</em></div></div></a>')


def og_image(g):
    ph = PHOTOS[g["photo"]]
    out = f"images/og/{g['slug']}.jpg"
    src = Image.open(os.path.join(ROOT, "images", ph[0] + ".webp")).convert("RGB")
    W, H = 1200, 630
    r = max(W / src.width, H / src.height)
    src = src.resize((round(src.width * r), round(src.height * r)), Image.LANCZOS)
    x = (src.width - W) // 2
    y = int((src.height - H) * 0.55)
    im = src.crop((x, y, x + W, y + H))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for i in range(H):
        a = int(70 + 150 * (i / H))
        d.line([(0, i), (W, i)], fill=(8, 36, 40, a))
    im = Image.alpha_composite(im.convert("RGBA"), ov)
    d = ImageDraw.Draw(im)
    fb = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 58)
    fs = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 30)
    t = re.sub(r"\s*[:|].*$", "", g["title"]) if len(g["title"]) > 44 else g["title"]
    lines, cur = [], ""
    for w in t.split():
        c = (cur + " " + w).strip()
        if d.textlength(c, font=fb) <= 1060: cur = c
        else: lines.append(cur); cur = w
    lines.append(cur)
    y0 = 330 - 36 * len(lines)
    d.rectangle((70, y0 - 28, 70 + 90, y0 - 22), fill=(214, 156, 98, 255))
    for ln in lines[:3]:
        d.text((70, y0), ln, font=fb, fill="white"); y0 += 72
    d.text((70, 548), "SERENIA BY HOUSE OF JETS  ·  KIWALE, PUNE", font=fs, fill=(244, 214, 170, 255))
    os.makedirs(os.path.dirname(os.path.join(ROOT, out)), exist_ok=True)
    im.convert("RGB").save(os.path.join(ROOT, out), "JPEG", quality=84, optimize=True)
    return out


def page(g, i):
    tpl = rd(TEMPLATE)
    CUR["folder"] = g["folder"]
    url = f"/{g['folder']}/{g['slug']}/"
    full = DOMAIN + url
    body = g["body"]()
    mins = minutes(body)
    g["mins"] = mins
    ph = PHOTOS[g["photo"]]
    og = og_image(g)
    og_alt = f"{BRAND}, Kiwale: {g['title']}"
    folder_cat = {"blog/serenia": ("Serenia project pages", "blog/serenia/"), "blog/buying-guides": ("Buying guides", "blog/buying-guides/")}[g["folder"]]
    kw = f"{g['title']}, Serenia, Serenia Kiwale, Serenia by House of Jets, flats in Kiwale Pune, simplex flats Pune, Mukai Chowk Kiwale, MahaRERA PM1260002602794"
    h = tpl
    h = re.sub(r"<title>.*?</title>", f"<title>{esc(g['title'])}</title>", h, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + esc(g["desc"]) + m.group(2), h, count=1)
    h = re.sub(r'(<meta name="keywords" content=")[^"]*(")', lambda m: m.group(1) + esc(kw) + m.group(2), h, count=1)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + full + m.group(2), h, count=1)
    for k, v in (("og:title", g["title"]), ("og:description", g["desc"]), ("og:url", full), ("og:image", f"{DOMAIN}/{og}"), ("og:image:alt", og_alt)):
        h = re.sub(rf'(<meta property="{k}" content=")[^"]*(")', lambda m, v=v: m.group(1) + esc(v) + m.group(2), h, count=1)
    tw = "".join(f'<meta name="twitter:{k}" content="{esc(v)}">\n' for k, v in (("title", g["title"]), ("description", g["desc"]), ("image", f"{DOMAIN}/{og}"), ("image:alt", og_alt)))
    h = re.sub(r'(<meta name="twitter:card" content="[^"]*">\n?)', lambda m: m.group(1) + ("\n" if not m.group(1).endswith("\n") else "") + tw, h, count=1)
    # preload and hero
    pre = f'<link rel="preload" as="image" href="{RM}images/{ph[0]}-800.webp" imagesrcset="{RM}images/{ph[0]}-640.webp 640w, {RM}images/{ph[0]}-800.webp 800w, {RM}images/{ph[0]}.webp 1600w" imagesizes="100vw" fetchpriority="high">'
    h = re.sub(r'<link rel="preload" as="image"[^>]*>', pre, h, count=1)
    hero = (f'<img src="{RM}images/{ph[0]}.webp" srcset="{RM}images/{ph[0]}-640.webp 640w, {RM}images/{ph[0]}-800.webp 800w, {RM}images/{ph[0]}.webp 1600w" sizes="100vw" '
            f'width="{ph[2]}" height="{ph[3]}" fetchpriority="high" decoding="async" alt="{esc(ph[1])}">')
    h = re.sub(r'<section class="bhero">\s*<img[^>]*>', lambda m: '<section class="bhero">\n' + hero, h, count=1)
    h = re.sub(r'<p class="crumbs">.*?</p>', f'<p class="crumbs">\n<a href="{RM}">Home</a> › <a href="{RM}blog/">Guides</a> › <a href="{RM}{folder_cat[1]}">{folder_cat[0].replace("Serenia project pages", "Serenia")}</a></p>', h, count=1, flags=re.S)
    h = re.sub(r'(<span class="tag-pill">).*?(</span>)', lambda m: m.group(1) + esc(g["cat"]) + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r"(<h1>).*?(</h1>)", lambda m: m.group(1) + f'<span class="h1-brand">Serenia Kiwale</span> {esc(g["h1"])}' + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r'(<p class="dek">).*?(</p>)', lambda m: m.group(1) + esc(g["dek"]) + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r"(</svg> )\d+ min read", lambda m: m.group(1) + f"{mins} min read", h, count=1)
    h = re.sub(r"(</svg> )\d{4}-\d{2}-\d{2}", lambda m: m.group(1) + PUB, h, count=1)
    wa = "https://wa.me/?text=" + quote(g["h1"][0].upper() + g["h1"][1:] + " " + full, safe=",:/")
    h = re.sub(r'<a href="https://wa\.me/\?text=[^"]*"', f'<a href="{wa}"', h, count=1)
    # article
    take = "".join(f"<li>{esc(x)}</li>" for x in g["takeaways"])
    rel = "".join(card_rel(ref(k), mins=2) for k in g["related"])
    pv, nx = ref(g["prev"]) if g["prev"] in EXISTING or g["prev"] in NEW else None, ref(g["nxt"]) if g["nxt"] in EXISTING or g["nxt"] in NEW else None
    def pn(r, cls, lab):
        return f'<a class="{cls}" href="{RM}{r["folder"]}/{r["slug"]}/"><small>{lab}</small>\n<b>{esc(r["title"])}</b></a>'
    article = (f'<article class="post-body">\n<div class="takeaways">\n<h2>Key takeaways</h2>\n<ul>{take}</ul>\n</div>\n{body}\n'
               '<div class="helpful">\n<b>Was this guide helpful?</b><button type="button" data-v="yes">Yes</button>\n<button type="button" data-v="no">Not really</button>\n<span class="thanks">Thanks for your feedback.</span></div>\n'
               f'<h2 class="relh">Related guides</h2>\n<div class="gcards two">\n{rel}</div>\n<div class="pn">\n{pn(pv, "prev", "← Previous guide")}\n{pn(nx, "next", "Next guide →")}</div>\n</article>')
    h = re.sub(r'<article class="post-body">.*?</article>', lambda m: article, h, count=1, flags=re.S)
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "\n".join(f'<li>\n<a href="#{a}">{t}</a></li>' for a, t in heads)
    h = re.sub(r'(<details class="toc">.*?<ol>).*?(</ol>)', lambda m: m.group(1) + "\n" + toc + "\n" + m.group(2), h, count=1, flags=re.S)
    # JSON-LD
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": g["h1"][0].upper() + g["h1"][1:], "description": g["desc"], "datePublished": PUB, "dateModified": PUB, "timeRequired": f"PT{mins}M",
         "image": f"{DOMAIN}/{og}", "mainEntityOfPage": full, "author": {"@type": "Organization", "name": BRAND, "url": DOMAIN + "/"},
         "publisher": {"@type": "Organization", "name": BRAND, "logo": {"@type": "ImageObject", "url": DOMAIN + "/images/logo/mark.png"}, "url": DOMAIN + "/"},
         "inLanguage": "en-IN", "articleSection": g["cat"], "wordCount": words(body), "about": {"@id": DOMAIN + "/#complex"}, "isPartOf": {"@id": DOMAIN + "/#website"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": DOMAIN + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": folder_cat[0], "item": DOMAIN + "/" + folder_cat[1]}, {"@type": "ListItem", "position": 4, "name": g["h1"][0].upper() + g["h1"][1:], "item": full}]}]}
    blocks = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', h, re.S))
    first = blocks[0]
    h = h[:first.start()] + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>" + h[first.end():]
    # sidebar text stays; make links in the template's aside relative-correct (same depth)
    wr(f"{g['folder']}/{g['slug']}/index.html", h)
    return h


def card_rel(r, mins=2):
    r = dict(r)
    ph = PHOTOS[r["photo"]]
    return (f'<a class="gcard rv" href="{RM}{r["folder"]}/{r["slug"]}/" data-title="{esc(r["title"])}" data-tags="project"><div class="im">'
            f'<img src="{RM}images/{ph[0]}-800.webp" width="800" height="500" loading="lazy" decoding="async" alt="{esc(ph[1])}"></div>'
            f'<div class="tx"><small>{r["cat"]}</small><h3>{esc(r["title"])}</h3><p>{esc(r.get("dek", ""))}</p>'
            f'<div class="ft"><span>{r.get("mins", mins)} min read</span><em>Read guide →</em></div></div></a>')


def insert_cards(path, pre, gs):
    h = rd(path)
    for g in gs:
        marker = f'href="{pre}{g["folder"]}/{g["slug"]}/"'
        if marker in h:
            h = re.sub(r'<a class="gcard rv" ' + re.escape(marker) + r'.*?</a>', lambda m: card(g, pre, g["mins"]), h, count=1, flags=re.S)
            continue
        end = h.index('<div class="empty">')
        pos = h.rfind("</div>", 0, end)      # the </div> that closes the gcards container
        h = h[:pos].rstrip("\n") + card(g, pre, g["mins"]) + "\n" + h[pos:]
    wr(path, h)


def hub_chips():
    p = "blog/index.html"
    h = rd(p)
    for tag, lab in (("plans", "Floor plans"), ("amenities", "Amenities"), ("finance", "Costs &amp; loans")):
        if f'data-tag="{tag}"' not in h:
            h = h.replace('<button type="button" data-tag="locality">Locality</button>', f'<button type="button" data-tag="locality">Locality</button>\n<button type="button" data-tag="{tag}">{lab}</button>', 1)
    wr(p, h)


def sitemap_html():
    p = "sitemap/index.html"
    h = rd(p)
    for sec, folder in (("Serenia project pages", "blog/serenia"), ("Guides", "blog/buying-guides")):
        m = re.search(rf"<h2>{re.escape(sec)}</h2>\s*<ul>(.*?)</ul>", h, re.S)
        if not m: continue
        add = ""
        for g in G:
            if g["folder"] == folder and f'/{g["slug"]}/' not in m.group(1):
                add += f'<li>\n<a href="../{folder}/{g["slug"]}/">{esc(g["title"])}</a></li>\n'
        if add:
            h = h[:m.end(1)] + add + h[m.end(1):]
    wr(p, h)


def inbound():
    adds = {
        "blog/serenia/serenia-floor-plans": ("Room-by-room detail: ", [("serenia-2-bhk-floor-plans-room-sizes", "2 BHK floor plans and room sizes"), ("serenia-3-bhk-floor-plans-room-sizes", "3 BHK floor plans and room sizes"), ("serenia-which-floor-plan-to-choose", "how to choose between the six plans")]),
        "blog/serenia/serenia-amenities": ("Amenity guides: ", [("serenia-swimming-pool-and-gym", "pool, gym and fitness"), ("serenia-clubhouse-party-hall-and-coworking", "clubhouse, party hall and co-working"), ("serenia-podium-garden-and-play-areas", "podium garden and play areas"), ("serenia-safety-ev-charging-power-backup", "security, EV charging and power backup")]),
        "blog/serenia/serenia-price-list": ("Worked numbers: ", [("../../buying-guides/serenia-price-per-sq-ft-explained", "price per sq ft explained"), ("../../buying-guides/serenia-home-loan-emi-examples", "home loan EMI examples")]),
        "blog/serenia/serenia-kiwale-overview": ("Going deeper: ", [("../../buying-guides/serenia-township-living-what-to-ask", "living in a 10-acre township"), ("serenia-which-floor-plan-to-choose", "choosing a floor plan")]),
    }
    for page_, (lead, links) in adds.items():
        p = page_ + "/index.html"
        h = rd(p)
        if 'class="morelinks"' in h:
            h = re.sub(r'<p class="morelinks">.*?</p>\n?', "", h, flags=re.S)
        ls = " · ".join(f'<a href="{(l if l.startswith("..") else "../" + l)}/">{t}</a>' for l, t in links)
        h = h.replace('<div class="helpful">', f'<p class="morelinks"><strong>{lead}</strong>{ls}</p>\n<div class="helpful">', 1)
        wr(p, h)


def main():
    for g in G:
        CUR["folder"] = g["folder"]
        g["mins"] = minutes(g["body"]())
    for i, g in enumerate(G):
        page(g, i)
    serenia = [g for g in G if g["folder"] == "blog/serenia"]
    buying = [g for g in G if g["folder"] == "blog/buying-guides"]
    insert_cards("blog/index.html", "../", G)
    insert_cards("blog/serenia/index.html", "../../", [g for g in G if g["folder"] == "blog/serenia"] + [])
    insert_cards("blog/buying-guides/index.html", "../../", buying)
    hub_chips()
    sitemap_html()
    inbound()
    tot = 0
    for g in G:
        print(f"{g['slug']}: {words(g['body']())} words, {len(g['title'])} title, {len(g['desc'])} desc")
        tot += 1
    print("pages:", tot)


if __name__ == "__main__":
    main()
