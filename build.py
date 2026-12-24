"""Builds the Amanah Picks static site into the repo folder given as argv[1]."""
import os
import sys

OUT = sys.argv[1]

DISCLOSURE_LINE = (
    '<p class="note"><strong>Disclosure:</strong> some links on Amanah Picks may be affiliate links. '
    'If you buy through them we may earn a small commission, at no extra cost to you. '
    'We only recommend halal products. <a href="{root}disclosure.html">Read more</a>.</p>'
)


def page(title, desc, body, root=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="awin-verification" content="Awin">
<meta name="mitgo-verification" content="4cdde6a9-db43-48da-88b0-a9b099de56fa" />
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<header><div class="wrap bar">
<a class="logo" href="{root}index.html">Amanah <span>Picks</span></a>
<nav><a href="{root}index.html#guides">Guides</a><a href="{root}about.html">About</a><a href="{root}disclosure.html">Disclosure</a></nav>
</div></header>
{body}
<footer><div class="wrap">
<p>&copy; 2026 Amanah Picks &middot; Honest, halal gift guides for Muslim families everywhere.
<span class="ar">&middot; أمانة في كل توصية</span></p>
<p><a href="{root}about.html">About</a> &middot; <a href="{root}disclosure.html">Affiliate disclosure</a> &middot; <a href="{root}privacy.html">Privacy policy</a> &middot; <a href="https://www.instagram.com/amanahpicks/">Instagram</a></p>
</div></footer>
</body>
</html>
"""


def write(path, html):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)


GUIDES = [
    ("guides/ramadan-gift-ideas.html", "Ramadan", "Ramadan gift ideas 2027",
     "Thoughtful, halal Ramadan gifts for family, friends, kids and new Muslims."),
    ("guides/best-prayer-mats.html", "Prayer", "How to choose a prayer mat (and our picks by need)",
     "Thick, travel, kids' and elderly-friendly prayer mats: what to look for before you buy."),
    ("guides/modest-eid-outfits-under-50.html", "Eid", "Modest Eid outfits under $50",
     "Abayas, kaftans, thobes and kids' Eid clothes that look special without overspending."),
]

# ---------- Extra guides (added 15 Dec 2026) ----------
EXTRA = [
 ("guides/gifts-for-parents.html", "Family", "Gifts for parents and grandparents",
  "Comfortable, meaningful gifts for the ones who taught us to pray.",
  """<p>The best gifts for parents and grandparents make daily worship easier or bring the family together. Here is what to look for, by need.</p>
{DISC}
<h2>For comfort in prayer</h2>
<div class="pick"><h3>Padded prayer mat</h3><p class="who">Best for: sore knees</p><p>Choose firm foam of 10 mm or more so they stay stable in sujood. See our <a href="best-prayer-mats.html">prayer mat guide</a>.</p></div>
<div class="pick"><h3>Prayer chair or low stool</h3><p class="who">Best for: anyone who prays seated</p><p>Look for a stable, foldable frame with a backrest and non-slip feet.</p></div>
<h2>For reading and reflection</h2>
<div class="pick"><h3>Large-print Quran with a stand</h3><p>Clear script, thick paper and a folding wooden stand. See <a href="how-to-choose-a-quran.html">how to choose a Quran</a>.</p></div>
<div class="pick"><h3>Book of duas or tafsir in their language</h3><p>Pick the language they read most comfortably, not the one we think they should read.</p></div>
<h2>For everyday use</h2>
<div class="pick"><h3>Alcohol-free attar set</h3><p>Small bottles of musk, oud or rose. See our <a href="alcohol-free-attar.html">attar buying guide</a>.</p></div>
<div class="pick"><h3>A warm, simple prayer shawl or thobe</h3><p>Natural fabrics, easy to wash, in their usual size (check the size chart).</p></div>
<h2>Tips</h2><ul><li>Practical beats fancy: they will use a good mat every day.</li><li>Add a handwritten note; it is often the part they keep.</li></ul>"""),
 ("guides/kids-ramadan-ideas.html", "Kids", "Kids' Ramadan: gifts and activities",
  "Calendars, books and small traditions that make Ramadan the month children look forward to.",
  """<p>Children remember Ramadan by its traditions. These ideas help them take part at their own level.</p>
{DISC}
<h2>Countdown and calendars</h2>
<div class="pick"><h3>30-day Ramadan calendar</h3><p class="who">Ages 3 to 10</p><p>Fill each pocket with a small good deed, a short dua or a date. Wooden and fabric calendars can be reused every year.</p></div>
<h2>Books</h2>
<div class="pick"><h3>Stories of the Prophets</h3><p>Choose books based on authentic sources, with simple language and no images of the Prophets.</p></div>
<div class="pick"><h3>Activity and colouring books</h3><p>Fasting charts, sticker rewards and simple dua cards keep younger children involved.</p></div>
<h2>Their own prayer space</h2>
<div class="pick"><h3>Kids' prayer mat and tasbih</h3><p>Small, light and washable, in designs without images of people or animals.</p></div>
<h2>Family traditions (free)</h2>
<ul><li>Let them hand out dates at iftar.</li><li>A "kindness jar": one note for each good deed.</li><li>Read one short surah together after Maghrib.</li></ul>"""),
 ("guides/alcohol-free-attar.html", "Fragrance", "Alcohol-free attar: how to buy",
  "Not every perfume is alcohol-free. Three quick checks before you buy attar or oud.",
  """<p>Attar is a concentrated perfume oil, traditionally made without alcohol. Many modern perfumes, including some sold as "oud", are alcohol-based sprays. Here is how to tell the difference.</p>
{DISC}
<h2>Three checks before you buy</h2>
<ol><li><strong>Read the ingredients.</strong> Avoid "alcohol", "alcohol denat.", "ethanol" or "SD alcohol". Perfume oils list a carrier oil instead.</li>
<li><strong>Look at the format.</strong> Roll-on bottles and small dabber bottles are usually oils. Spray bottles are usually alcohol-based.</li>
<li><strong>Ask the seller if unsure.</strong> A good seller will confirm in writing.</li></ol>
<h2>Popular scent families</h2>
<div class="pick"><h3>Musk</h3><p>Clean and soft; a safe gift if you don't know their taste.</p></div>
<div class="pick"><h3>Oud</h3><p>Rich and woody; strong, so a little goes a long way.</p></div>
<div class="pick"><h3>Rose and amber</h3><p>Warm and sweet; popular for Eid.</p></div>
<h2>Where to buy</h2>
<div class="pick"><h3>Perfume oils at Emirates Oud (UK shop)</h3><p>Musk, oud and rose oils from Al Rehab, Lattafa and Ard Al Zaafaran, with small bottles from about &pound;3. The shop describes this collection as alcohol-free. Its other sections sell sprays, so stay in the perfume oil section and check the label.</p><p>Delivers to the UK, the US and selected European countries. Code <strong>NABILALHARRASI</strong> takes 5% off.</p><p><a class="btn" href="https://emiratesoud.co.uk/collections/perfume-oil?ref=nabilalharrasi" rel="sponsored nofollow noopener" target="_blank">See the perfume oils &rarr;</a></p></div>
<p>We only link to attars the seller describes as alcohol-free. Listings change, so check the ingredients again before you pay.</p>"""),
 ("guides/iftar-host-gifts.html", "Ramadan", "Gifts for an iftar host",
  "Thoughtful gifts to bring when you're invited to iftar, from dates to serving sets.",
  """<p>Invited to iftar? A small gift thanks your host. The best ones get used every evening of Ramadan.</p>
{DISC}
<div class="pick"><h3>Quality dates</h3><p>Ajwa, Medjool or Khalas in a nice box. Check the packing date and origin.</p></div>
<div class="pick"><h3>A dates and coffee serving set</h3><p>A simple tray, small bowls or a dallah (Arabic coffee pot) is a lasting reminder of your visit.</p></div>
<div class="pick"><h3>Bakhoor or an incense burner</h3><p>Popular in the Gulf for welcoming guests. Choose a stable, heat-safe burner.</p></div>
<div class="pick"><h3>Something for their children</h3><p>A small book or calendar for the kids always wins the parents over. See <a href="kids-ramadan-ideas.html">kids' Ramadan ideas</a>.</p></div>
<h2>Etiquette tips</h2><ul><li>Arrive a little before Maghrib, not right at the adhan.</li><li>Bring dates or water if you're unsure; they are always welcome.</li></ul>"""),
 ("guides/how-to-choose-a-quran.html", "Quran", "How to choose a Quran (for yourself or as a gift)",
  "Script, size, translation and paper: what to check before buying a Quran.",
  """<p>A Quran is a gift that is read for years. These details make the difference.</p>
{DISC}
<h2>What to check</h2>
<ul><li><strong>Script:</strong> Uthmani (used in most Arab countries) or Indo-Pak (common in South Asia). Pick the one the reader learned with.</li>
<li><strong>Size:</strong> pocket for travel, standard for daily reading, large print for older eyes.</li>
<li><strong>Translation:</strong> Arabic only, or with a translation in their language. Check the translator is well known.</li>
<li><strong>Colour-coded tajweed:</strong> helpful for learners and children.</li>
<li><strong>Paper and binding:</strong> thick paper that doesn't show through, and a sewn binding that lies flat.</li>
<li><strong>Printer:</strong> reputable printers check for errors; look for a certification page.</li></ul>
<h2>Good to add</h2>
<div class="pick"><h3>A folding stand (rehal)</h3><p>Wooden or acrylic, keeps the Quran off the floor.</p></div>
<div class="pick"><h3>A cover or pouch</h3><p>Protects it in a bag or on a shelf.</p></div>"""),
 ("guides/gifts-for-new-muslims.html", "Gifts", "Gifts for new Muslims (reverts)",
  "Simple, practical gifts that help a new Muslim learn and feel welcome.",
  """<p>A new Muslim is learning a lot at once. The best gifts are simple, practical and in their own language.</p>
{DISC}
<div class="pick"><h3>A Quran with translation</h3><p>In their first language, with clear Arabic. See <a href="how-to-choose-a-quran.html">how to choose a Quran</a>.</p></div>
<div class="pick"><h3>A beginner's guide to salah</h3><p>Step-by-step pictures (without faces) and transliteration help a lot.</p></div>
<div class="pick"><h3>A prayer mat and a Qibla compass</h3><p>A light, washable mat they can use anywhere. See our <a href="best-prayer-mats.html">prayer mat guide</a>.</p></div>
<div class="pick"><h3>Modest everyday wear</h3><p>A simple thobe, or a plain scarf and long cardigan, in a neutral colour.</p></div>
<p><strong>The best gift is free:</strong> invite them to iftar, and introduce them to people at the mosque.</p>"""),
 ("guides/order-by-dates-ramadan-eid-2027.html", "Planning", "Order-by dates for Ramadan and Eid 2027",
  "When to order online so gifts arrive before Ramadan and Eid al-Fitr 2027.",
  """<p>Ramadan 2027 is expected to start around 8 February and Eid al-Fitr around 10 March. Exact dates depend on the moon sighting.</p>
{DISC}
<h2>Suggested order-by dates</h2>
<table><tr><th>Shipping type</th><th>For Ramadan</th><th>For Eid al-Fitr</th></tr>
<tr><td>International standard (2 to 4 weeks)</td><td>by 10 January</td><td>by 8 February</td></tr>
<tr><td>International express (5 to 10 days)</td><td>by 25 January</td><td>by 25 February</td></tr>
<tr><td>Local / same country (2 to 5 days)</td><td>by 1 February</td><td>by 3 March</td></tr></table>
<p>These are estimates. Always check the store's delivery estimate for your country, and allow extra time for customs.</p>"""),
]
for p, tag, t, d, _ in EXTRA:
    GUIDES.append((p, tag, t, d))

# ---------- Home ----------
cards = "".join(
    f'<a class="card" href="{p}"><div class="tag">{tag}</div><h3>{t}</h3><p>{d}</p></a>'
    for p, tag, t, d in GUIDES
)
home = f"""<main class="wrap">
<section class="hero">
<h1>Honest, halal gift guides for Muslim families everywhere</h1>
<p>Prayer mats, Qurans, modest wear, Ramadan and Eid gifts: hand-picked, clearly explained, and always halal.
No alcohol, nothing 18+, no gambling, no interest-based finance. Ever.</p>
<p class="ar">دليل هدايا حلال وصادق للعائلات المسلمة حول العالم</p>
</section>
<h2 id="guides">Latest guides</h2>
<div class="grid">{cards}</div>
{DISCLOSURE_LINE.format(root="")}
</main>"""
write("index.html", page("Amanah Picks: halal gift guides for Muslim families",
                         "Honest, halal gift guides: prayer mats, modest wear, Ramadan and Eid gifts.", home))

# ---------- Ramadan gifts ----------
ramadan = f"""<main class="wrap"><article>
<div class="tag">Ramadan</div>
<h1>Ramadan gift ideas 2027</h1>
<p>Ramadan 2027 is expected to begin around 8 February (the exact date depends on the moon sighting).
A good Ramadan gift helps someone worship, reflect or share. Here are ideas by person, with what to look for.</p>
{DISCLOSURE_LINE.format(root="../")}
<p class="note">How we pick: we compare materials, sizes, seller ratings and return policies. We say clearly when we have not used a product ourselves.</p>

<h2>For parents and grandparents</h2>
<div class="pick"><h3>A large-print Quran with a sturdy stand</h3>
<p class="who">Best for: eyesight that is not what it was</p>
<p>Look for clear Uthmani script, thick paper that does not show through, and a wooden or acrylic rehal (stand) that folds flat.</p></div>
<div class="pick"><h3>A padded prayer mat or prayer chair</h3>
<p class="who">Best for: sore knees or back</p>
<p>Foam-padded mats (10 mm or more) or a low prayer stool make long Taraweeh prayers easier. See our <a href="best-prayer-mats.html">prayer mat guide</a>.</p></div>

<h2>For the home</h2>
<div class="pick"><h3>A Ramadan calendar or countdown for the family</h3>
<p class="who">Best for: families with children</p>
<p>Wooden or fabric calendars with 30 pockets, filled with a small good deed or dua each day, build habits kids remember.</p></div>
<div class="pick"><h3>Dates and a serving set</h3>
<p class="who">Best for: hosts of iftar</p>
<p>Quality dates (Ajwa, Medjool, Khalas) with a simple serving tray are a classic gift that always gets used.</p></div>

<h2>For kids</h2>
<div class="pick"><h3>Islamic story books and activity books</h3>
<p class="who">Best for: ages 3 to 10</p>
<p>Choose books with authentic stories of the Prophets and simple duas. Activity books (colouring, sticker charts for fasting) keep young ones involved.</p></div>
<div class="pick"><h3>A kids' prayer mat</h3>
<p class="who">Best for: little ones copying their parents</p>
<p>Small, light and washable. Choose designs without images of people or animals.</p></div>

<h2>For friends, colleagues and new Muslims</h2>
<div class="pick"><h3>A pocket dhikr counter or tasbih</h3>
<p>Simple, useful and affordable. Wooden or stone beads, or a small digital counter.</p></div>
<div class="pick"><h3>A printable or digital Ramadan planner</h3>
<p>Planners for Quran reading, duas and daily goals. Look for Arabic and English versions.</p></div>
<div class="pick"><h3>An attar (alcohol-free perfume oil)</h3>
<p>Check the label says alcohol-free. Musk, oud and rose are popular choices.</p></div>

<h2>Tips before you buy</h2>
<ul>
<li>Order by mid-January: international shipping can take 2 to 4 weeks before Ramadan.</li>
<li>Check the return policy, especially for clothing and Qurans with printing errors.</li>
<li>Avoid gifts with images of living beings for Islamic items.</li>
</ul>
</article></main>"""
write(GUIDES[0][0], page("Ramadan gift ideas 2027 | Amanah Picks", GUIDES[0][3], ramadan, root="../"))

# ---------- Prayer mats ----------
mats = f"""<main class="wrap"><article>
<div class="tag">Prayer</div>
<h1>How to choose a prayer mat (and our picks by need)</h1>
<p>A prayer mat is used five times a day, so small details matter: thickness, size, grip and how easy it is to clean.</p>
{DISCLOSURE_LINE.format(root="../")}

<h2>What to look for</h2>
<ul>
<li><strong>Thickness:</strong> 5 to 8 mm is standard. 10 mm or more (foam or memory foam) helps sore knees.</li>
<li><strong>Size:</strong> about 70 x 110 cm for adults. Taller people should look for 120 cm or longer.</li>
<li><strong>Non-slip back:</strong> essential on tile or wooden floors.</li>
<li><strong>Material:</strong> velvet and chenille feel soft; cotton and jute breathe well in hot climates.</li>
<li><strong>Cleaning:</strong> machine-washable mats are best for kids and travel.</li>
<li><strong>Design:</strong> simple patterns with no images of living beings, and a clear direction marker.</li>
</ul>

<h2>Picks by need</h2>
<div class="pick"><h3>Padded mat for knees and joints</h3>
<p class="who">Look for: 10 to 20 mm foam, firm (not squishy) so you stay stable in sujood</p></div>
<div class="pick"><h3>Travel mat</h3>
<p class="who">Look for: thin, folds into a pouch, ideally with a small compass or Qibla card</p></div>
<div class="pick"><h3>Kids' mat</h3>
<p class="who">Look for: small size, light, washable, bright colours without images of people or animals</p></div>
<div class="pick"><h3>Prayer chair or stool</h3>
<p class="who">For: elderly or anyone who cannot do sujood on the floor; choose a stable, foldable frame</p></div>
<div class="pick"><h3>Gift-boxed set</h3>
<p class="who">For: weddings, Eid and new Muslims; usually a mat, tasbih and Quran or dua book</p></div>

<p>We will add specific products with honest notes as we compare them. If we have not used a product ourselves, we will say so.</p>
</article></main>"""
write(GUIDES[1][0], page("How to choose a prayer mat | Amanah Picks", GUIDES[1][3], mats, root="../"))

# ---------- Eid outfits ----------
eid = f"""<main class="wrap"><article>
<div class="tag">Eid</div>
<h1>Modest Eid outfits under $50</h1>
<p>Eid clothes should feel special without costing a fortune. Here is how to find modest outfits for the whole family under about $50 each.</p>
{DISCLOSURE_LINE.format(root="../")}

<h2>For women</h2>
<div class="pick"><h3>Open abaya over a simple dress</h3>
<p>The most versatile choice: wear it again all year. Look for crepe or nidha fabric, which drapes well and does not wrinkle easily.</p></div>
<div class="pick"><h3>Kaftan or jalabiya</h3>
<p>Comfortable for long family visits. Choose loose cuts and non-sheer fabric, and check the length in the size chart.</p></div>
<div class="pick"><h3>A new hijab to match</h3>
<p>Jersey for everyday comfort, chiffon for occasions. A set of two or three colours often costs less than single scarves.</p></div>

<h2>For men</h2>
<div class="pick"><h3>Thobe or dishdasha</h3>
<p>Cotton blends are cooler and easier to iron. Check sleeve and length measurements, as sizes vary by country.</p></div>
<div class="pick"><h3>Kurta set</h3>
<p>A good option under $50, especially in cotton or linen blends.</p></div>

<h2>For kids</h2>
<div class="pick"><h3>Matching family colours</h3>
<p>Kids love matching their parents. Choose soft fabrics and easy fastenings for little ones.</p></div>

<h2>Shopping tips</h2>
<ul>
<li>Order at least 3 weeks before Eid if the seller ships internationally.</li>
<li>Read the size chart, not just S/M/L: modest-wear sizes differ between brands.</li>
<li>Check the fabric is not see-through, and the length covers properly.</li>
</ul>
</article></main>"""
write(GUIDES[2][0], page("Modest Eid outfits under $50 | Amanah Picks", GUIDES[2][3], eid, root="../"))

# ---------- About ----------
about = """<main class="wrap"><article>
<h1>About Amanah Picks</h1>
<p><strong>Amanah</strong> (أمانة) means trust. Amanah Picks is a small, independent guide to halal lifestyle products for Muslim families around the world: prayer essentials, Islamic books, modest clothing, halal skincare, gifts for Ramadan and Eid, and more.</p>
<h2>Our rules</h2>
<ul>
<li>We only recommend halal products. Never alcohol, adult products, gambling, or interest-based finance.</li>
<li>We are honest: no fake reviews, no invented test results, no fake urgency. If we have not used a product, we say so.</li>
<li>We clearly disclose affiliate links.</li>
</ul>
<h2>Contact</h2>
<p>Suggestions and corrections are welcome: <a href="mailto:alnaader_2009@hotmail.com">alnaader_2009@hotmail.com</a></p>
</article></main>"""
write("about.html", page("About | Amanah Picks", "About Amanah Picks and our halal, honest rules.", about))

# ---------- Disclosure ----------
disc = """<main class="wrap"><article>
<h1>Affiliate disclosure</h1>
<p>Amanah Picks takes part in affiliate programs. This means some links on this site are affiliate links: if you click one and buy something, the store may pay us a small commission. You pay the normal price; the commission does not cost you anything extra.</p>
<p>Commissions help us keep writing free guides. They never decide what we recommend: we only feature products that are halal and that we believe are good value, and we say when we have not used a product ourselves.</p>
<p>We do not promote alcohol, adult products, gambling, or interest-based finance, whatever the commission.</p>
</article></main>"""
write("disclosure.html", page("Affiliate disclosure | Amanah Picks", "How Amanah Picks uses affiliate links.", disc))

privacy = """<main class="wrap"><article>
<h1>Privacy policy</h1>
<p>Last updated: 15 December 2026.</p>
<p>Amanah Picks is a static website. We do not ask you to create an account, and we do not collect your name, email or payment details on this site.</p>
<h2>Affiliate links and cookies</h2>
<p>When you click an affiliate link, the store you visit (or its affiliate network) may set a cookie to record that you came from Amanah Picks, so we can be credited if you buy. Those cookies are controlled by the store or network under their own privacy policies.</p>
<h2>Hosting</h2>
<p>This site is hosted on GitHub Pages, which may log basic technical data such as IP addresses for security. See GitHub's privacy statement for details.</p>
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:alnaader_2009@hotmail.com">alnaader_2009@hotmail.com</a></p>
</article></main>"""
write("privacy.html", page("Privacy policy | Amanah Picks", "Amanah Picks privacy policy.", privacy))


# ---------- Extra guide pages ----------
for p, tag, t, d, body in EXTRA:
    html = f'<main class="wrap"><article>\n<div class="tag">{tag}</div>\n<h1>{t}</h1>\n' + body.replace("{DISC}", DISCLOSURE_LINE.format(root="../")) + '\n</article></main>'
    write(p, page(f"{t} | Amanah Picks", d, html, root="../"))

# ---------- Sitemap / robots ----------
BASE = "https://alharrasifpv.github.io/amanahpicks-site/"
urls = ["", "about.html", "disclosure.html", "privacy.html"] + [g[0] for g in GUIDES]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")

write(".nojekyll", "")
write("README.md", "# Amanah Picks\n\nStatic site for Amanah Picks (halal gift guides). Plain HTML and CSS, served by GitHub Pages.\n")
print("built")
