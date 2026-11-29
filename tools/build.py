"""Builds the HTML pages from shared parts (header, footer, menu data).
Edit this file, then run:  python3 tools/build.py
The generated .html files are plain static HTML; no build step is needed to host them."""
import os, json, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# ---------------------------------------------------------------- photographs
# All from Unsplash (free Unsplash License). id: photographer
P = {
 'hero': ('1767114915989-c6ab3c8fc42e', 'Chetanya Sharma', 'Three bowls of Indian curries served with rice and spices'),
 'room': ('1766832255363-c9f060ade8b0', 'Tanja Tepavac', 'Dining tables laid for service in a warm restaurant interior'),
 'room2': ('1687648431656-da99da578d50', 'Miyuki Oikawa', 'Softly lit dining room with white tablecloths'),
 'room3': ('1636405188904-bc706f07aa37', 'Jelezniac Bianca', 'Restaurant seating with wooden tables and chairs'),
 'table': ('1772404245181-3701c768fe06', 'Alexander Mass', 'Formal table setting with flowers and candles'),
 'candle': ('1758705477576-8783430d55b6', 'Tómas Rekstad', 'Decorated dining table with a lit candle and flowers'),
 'glasses': ('1751011983324-fe9d30fe9efd', 'Julie Mallet', 'Restaurant table set with glasses and cutlery'),
 'spices': ('1784501025488-001592b6ee31', 'Jameson Berrios', 'Mounds of colourful whole and ground spices'),
 'spread': ('1631452180539-96aca7d48617', 'Kalyani Akella', 'Table spread with bowls of Indian food'),
 'paneer': ('1788843304145-bec146aa83c5', 'Ashwini Chaudhary', 'Skewers of marinated paneer, mushrooms and peppers'),
 'samosa': ('1601050690597-df0568f70950', 'Kabir Cheema', 'Samosas with green chilli and pomegranate seeds'),
 'tandoori': ('1775211578178-61f06027adf3', 'Nidhi Mathur', 'Tandoori chicken with flatbread and yoghurt dip'),
 'wings': ('1727280376746-b89107a5b0df', 'Madhurima Basak', 'Tray of spiced chicken wings with a dipping sauce'),
 'tikka': ('1742599361574-6fb156181466', 'Imad 786', 'Creamy chicken tikka masala'),
 'pbm': ('1631452180519-c014fe946bc7', 'Kalyani Akella', 'Paneer curry in a metal bowl beside rice'),
 'dal': ('1788601988466-9f361c34c6cb', 'Zoshua Colah', 'Bowl of dal makhani with rice, onion salad and flatbread'),
 'salmon': ('1574484284002-952d92456975', 'Khloe Arledge', 'Salmon in a creamy sauce with lemon and herbs'),
 'biryani': ('1589302168068-964664d93dc0', 'Shreyak Singh', 'Plate of chicken biryani'),
 'mutton_b': ('1631515243349-e0cb75fb8d3a', 'Mario Raj', 'White bowl of biryani rice and meat'),
 'kol_b': ('1633945274309-2c16c9682a8c', 'Shourav Sheikh', 'Biryani served on a white plate'),
 'handi_b': ('1752673508949-f4aeeaef75f0', 'Anoof C', 'Rice dish served in a clay bowl'),
 'chaap': ('1742599361539-f096753d1100', 'Imad 786', 'Chicken curry served with rice'),
 'rezala': ('1690401767645-595de0e0e5f8', 'Pixelsnap Visualz', 'Pale, creamy stew in a white bowl'),
 'korma': ('1708782344137-21c48d98dfcc', 'Rimsha Noor', 'Bowl of rich meat curry on a wooden table'),
 'kebab': ('1777891257717-6a83ac8e0bac', 'Husien Bisky', 'Grilled meat skewers with flatbread and charred vegetables'),
 'noodles': ('1585032226651-759b368d7246', 'Orijit Chatterjee', 'Stir-fried noodles with vegetables'),
 'rice': ('1512058564366-18510be2db19', 'Annie Spratt', 'Bowl of fried rice'),
 'momo': ('1783699373851-7dc900256c25', 'Umut Hasanoglu', 'Steamed dumplings with sauce on a plate'),
 'chilli': ('1710508774177-7ac2f3492675', 'Sxanghai Joe', 'Sauce-glazed meat on a white plate'),
 'jamun': ('1593701461250-d7b22dfd3a77', 'Jaikishan Patel', 'Gulab jamun in a black pan'),
 'sweets': ('1769576918185-f4f57316d78a', 'Maakhanbhog Sweets', 'Round Indian sweets topped with pistachios'),
 'jalebi': ('1778448806852-db6a837fa98f', 'Shoeib Abolhassani', 'Golden jalebi arranged on a plate'),
 'berries': ('1605194000384-439c3ced8d15', 'Prchi Palwe', 'Strawberries served in a black bowl'),
 'lassi': ('1623065422902-30a2d299bbe4', 'Julia Zyablova', 'Glass of mango lassi beside a fresh mango'),
 'chai': ('1761483281417-778013dc0177', 'Ajoy Das', 'Tea being poured into small clay cups'),
 'mint': ('1634496064950-02f043806b09', 'Abhishek Hajare', 'Green mint drink with two straws'),
 'cooler': ('1499638673689-79a0b5115d87', 'Jennifer Pallian', 'Red iced drink with a sprig of greenery'),
}

def url(key, w, ratio=None):
    u = f'https://images.unsplash.com/photo-{P[key][0]}?auto=format&fit=crop&q=75&w={w}'
    if ratio:
        u += f'&h={round(w / ratio)}'
    return u.replace('&', '&amp;')

def img(key, ratio, sizes='100vw', widths=(400, 700, 1100), eager=False, cls=''):
    srcset = ', '.join(f'{url(key, w, ratio)} {w}w' for w in widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{url(key, widths[1], ratio)}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{widths[1]}" height="{round(widths[1] / ratio)}" alt="{P[key][2]}" {load} decoding="async">')

# ---------------------------------------------------------------- menu (demo)
MENU = [
 ('starters', 'Starters', [
  ('Tandoori Paneer Tikka', 345, 'veg', 'paneer', 'Hung-curd marinated paneer with peppers and mushrooms, charred in the tandoor.'),
  ('Punjabi Samosa', 195, 'veg', 'samosa', 'Flaky pastry filled with spiced potato and peas, with tamarind and mint chutneys.'),
  ('Tandoori Chicken', 425, 'non', 'tandoori', 'Chicken in Kashmiri chilli and yoghurt, roasted until smoky at the edges.'),
  ('Charcoal Chicken Wings', 365, 'non', 'wings', 'Wings tossed in ginger, garlic and roasted cumin, finished over coals.'),
 ]),
 ('mains', 'Main Course', [
  ('Chicken Tikka Masala', 445, 'non', 'tikka', 'Charred chicken tikka folded into a tomato, cream and fenugreek gravy.'),
  ('Paneer Butter Masala', 385, 'veg', 'pbm', 'Soft paneer in a velvety tomato and cashew sauce with a touch of butter.'),
  ('Royal Dal Makhani', 325, 'veg', 'dal', 'Black lentils simmered slowly overnight, finished with cream.'),
  ('Salmon in Lemon Cream', 695, 'non', 'salmon', 'Our continental plate: seared salmon, lemon cream sauce and fresh herbs.'),
 ]),
 ('biryani', 'Biryani', [
  ('Royal Chicken Biryani', 425, 'non', 'biryani', 'Saffron basmati and tender chicken, sealed and cooked on dum. Served with raita.'),
  ('Mutton Dum Biryani', 495, 'non', 'mutton_b', 'Slow-cooked mutton layered with long-grain rice, fried onion and kewra.'),
  ('Kolkata Chicken Biryani', 375, 'non', 'kol_b', 'The city favourite: fragrant, lightly spiced rice with chicken, potato and egg.'),
  ('Clay Pot Handi Biryani', 445, 'non', 'handi_b', 'Chicken biryani finished and brought to the table in an earthen handi.'),
 ]),
 ('mughlai', 'Mughlai Specials', [
  ('Mughlai Chicken Chaap', 395, 'non', 'chaap', 'Chicken leg braised in a poppy seed, cashew and ghee gravy.'),
  ('Special Mutton Kebab', 545, 'non', 'kebab', 'Hand-minced mutton with whole spices, grilled on skewers, with flatbread.'),
  ('Mutton Rezala', 545, 'non', 'rezala', 'A pale, aromatic yoghurt and cashew stew scented with kewra.'),
  ('Nawabi Mutton Korma', 525, 'non', 'korma', 'Mutton in a deep brown-onion gravy with mace and green cardamom.'),
 ]),
 ('chinese', 'Chinese', [
  ('Vegetable Hakka Noodles', 295, 'veg', 'noodles', 'Wok-tossed noodles with crisp vegetables and spring onion.'),
  ('Burnt Garlic Fried Rice', 285, 'veg', 'rice', 'Jasmine rice stir-fried over high heat with golden garlic.'),
  ('Steamed Chicken Momos', 265, 'non', 'momo', 'Hand-folded dumplings with a fiery red chilli dip.'),
  ('Kolkata Chilli Chicken', 365, 'non', 'chilli', 'Crisp chicken glazed with soy, green chilli and onion.'),
 ]),
 ('desserts', 'Desserts', [
  ('Gulab Jamun', 165, 'veg', 'jamun', 'Warm milk dumplings soaked in cardamom and rose syrup.'),
  ('Pistachio Sandesh', 195, 'veg', 'sweets', 'Delicate Bengali chhena sweets topped with pistachio.'),
  ('Saffron Jalebi', 175, 'veg', 'jalebi', 'Crisp, syrup-filled spirals fried to order.'),
  ('Strawberries and Cream', 225, 'veg', 'berries', 'Fresh seasonal strawberries with lightly sweetened vanilla cream.'),
 ]),
 ('beverages', 'Beverages', [
  ('Mango Lassi', 175, 'veg', 'lassi', 'Thick churned yoghurt with ripe mango and a pinch of cardamom.'),
  ('Kulhad Masala Chai', 95, 'veg', 'chai', 'Ginger and cardamom tea poured into a clay cup.'),
  ('Fresh Mint Cooler', 155, 'veg', 'mint', 'Muddled mint, lime and soda over ice.'),
  ('Hibiscus Berry Cooler', 185, 'veg', 'cooler', 'Tart hibiscus and berry infusion served chilled.'),
 ]),
]

# ---------------------------------------------------------------- shared parts
NAV = [('index.html', 'Home'), ('about.html', 'About'), ('menu.html', 'Menu'),
       ('gallery.html', 'Gallery'), ('contact.html', 'Contact')]

def header(page):
    on = ' aria-current="page"'
    links = ''.join(f'<li><a href="{h}"{on if h == page else ""}>{t}</a></li>' for h, t in NAV)
    cur = ' aria-current="page"' if page == 'reservation.html' else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="index.html"><img src="assets/logo/logo-header-dark-bg.svg" width="260" height="62" alt="The Royal Plate, home"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav" hidden><span class="bars" aria-hidden="true"></span><span class="sr">Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main">
      <ul>{links}</ul>
      <a class="btn btn-gold" href="reservation.html"{cur}>Reserve a Table</a>
    </nav>
  </div>
</header>'''

HOURS = '''<dl class="hours">
  <div><dt>Monday to Thursday</dt><dd>12:00 pm to 10:30 pm</dd></div>
  <div><dt>Friday to Sunday</dt><dd>12:00 pm to 11:30 pm</dd></div>
</dl>'''
ADDRESS = '12 Demo Lane, Park Street Area<br>Kolkata 700016, West Bengal<br><span class="demo-tag">Fictional demo address</span>'

def footer():
    links = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV + [('reservation.html', 'Reservations')])
    return f'''<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="assets/logo/logo-stacked-gold.svg" width="260" height="200" alt="The Royal Plate: Where Every Bite Tells a Story." loading="lazy">
    </div>
    <div><h2>Visit</h2><address>{ADDRESS}</address></div>
    <div><h2>Hours</h2>{HOURS}</div>
    <div><h2>Explore</h2><ul class="foot-links">{links}<li><a href="credits.html">Photo credits</a></li></ul></div>
  </div>
  <div class="wrap foot-note">
    <p>The Royal Plate is a fictional restaurant. This is a portfolio demonstration website: names, prices, hours and contact details are sample content.</p>
  </div>
</footer>
<div class="dock">
  <a href="menu.html">Menu</a>
  <a href="#" data-whatsapp>WhatsApp</a>
  <a class="dock-main" href="reservation.html">Reserve</a>
</div>
<dialog class="notice" id="notice" aria-labelledby="notice-title">
  <h2 id="notice-title">Demo contact</h2>
  <p id="notice-text"></p>
  <form method="dialog"><button class="btn btn-burgundy">Close</button></form>
</dialog>
<script src="assets/js/config.js"></script>
<script src="assets/js/main.js"></script>'''

def page(name, title, desc, body, head='', scripts=''):
    ld = ''
    if name == 'index.html':
        ld = '<script type="application/ld+json">' + json.dumps({
            '@context': 'https://schema.org', '@type': 'WebSite', 'name': 'The Royal Plate (demo)',
            'description': desc}) + '</script>\n'
    out = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#501C29">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/logo/og-image.png">
<link rel="icon" href="assets/logo/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/logo/apple-touch-icon.png">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="preload" href="assets/fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/styles.css">
<script>document.documentElement.className = "js";</script>
{head}{ld}</head>
<body>
{header(name)}
<main id="main">
{body}
</main>
{footer()}
{scripts}</body>
</html>
'''
    open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(out)

def inr(n):
    return f'<span class="price"><span class="sr">Price: </span>₹{n:,}</span>'

def mark(v):
    label = 'Vegetarian' if v == 'veg' else 'Non-vegetarian'
    return f'<span class="diet diet-{v}" role="img" aria-label="{label}" title="{label}"></span>'

def dish(name, price, v, key, text):
    return f'''<li class="dish">
  <div class="dish-photo">{img(key, 1, '(min-width: 700px) 128px, 92px', (120, 260, 400))}</div>
  <div class="dish-body">
    <div class="dish-line"><h3>{name}</h3><span class="leader" aria-hidden="true"></span>{inr(price)}</div>
    <p>{mark(v)}{text}</p>
  </div>
</li>'''

def page_head(title, intro, key):
    return f'''<section class="page-head">
  <div class="wrap page-head-grid">
    <div><h1>{title}</h1><p>{intro}</p></div>
    <div class="arch arch-small">{img(key, 4/5, '(min-width: 800px) 320px, 70vw', eager=True)}</div>
  </div>
</section>'''

SIGNATURES = [
 ('Royal Chicken Biryani', 425, 'biryani', 'Long-grain basmati, saffron milk and chicken marinated overnight. The pot is sealed with dough and left on a slow flame, then opened for you.'),
 ('Mughlai Chicken Chaap', 395, 'chaap', 'A Kolkata classic. Chicken leg braised gently with poppy seed, cashew and ghee until the gravy turns glossy. Order it with rumali roti.'),
 ('Special Mutton Kebab', 545, 'kebab', 'Mutton minced by hand, seasoned with roasted whole spices and cooked over charcoal. Served hot with flatbread, onion and mint chutney.'),
]

def signatures():
    rows = ''.join(f'''<article class="sig">
  <div class="sig-photo">{img(k, 4/3, '(min-width: 860px) 55vw, 100vw', (500, 900, 1300))}</div>
  <div class="sig-text"><h3>{n}</h3><p>{t}</p><p class="sig-price">{inr(p)}</p></div>
</article>''' for n, p, k, t in SIGNATURES)
    return f'''<section class="section dark" id="signatures">
  <div class="wrap">
    <div class="section-head"><h2>Signature dishes</h2><p>Three plates our demo kitchen would be proud to be known for.</p></div>
    {rows}
  </div>
</section>'''

GALLERY = [
 ('room', 'interior', 'The main dining room', 4/3), ('biryani', 'signature', 'Royal Chicken Biryani', 4/5),
 ('table', 'tables', 'A table set for an occasion', 4/5), ('spread', 'food', 'A shared Indian spread', 4/3),
 ('kebab', 'signature', 'Special Mutton Kebab', 4/3), ('room2', 'interior', 'Evening service', 4/5),
 ('paneer', 'food', 'From the tandoor', 4/5), ('candle', 'tables', 'Candlelit dinner', 4/3),
 ('chaap', 'signature', 'Mughlai Chicken Chaap', 4/3), ('room3', 'interior', 'Warm wood seating', 4/5),
 ('glasses', 'tables', 'Ready for guests', 4/3), ('jalebi', 'food', 'Something sweet', 4/5),
]

def tiles(items):
    out = []
    for k, cat, cap, r in items:
        out.append(f'''<li data-cat="{cat}"><a class="tile" href="{url(k, 1600)}" data-caption="{cap}">
  {img(k, r, '(min-width: 900px) 33vw, 50vw', (300, 600, 900))}<span class="tile-cap">{cap}</span></a></li>''')
    return ''.join(out)

LIGHTBOX = '''<dialog class="lightbox" id="lightbox" aria-label="Photo viewer">
  <figure><img alt="" id="lb-img"><figcaption id="lb-cap" aria-live="polite"></figcaption></figure>
  <button type="button" class="lb-close" data-lb="close" aria-label="Close photo viewer">&times;</button>
  <button type="button" class="lb-prev" data-lb="prev" aria-label="Previous photo">&#8249;</button>
  <button type="button" class="lb-next" data-lb="next" aria-label="Next photo">&#8250;</button>
</dialog>'''

CTA = '''<section class="section burgundy cta">
  <div class="wrap narrow">
    <h2>Your table, whenever the occasion calls</h2>
    <p>Family lunches, anniversaries, or a long dinner with old friends. Choose a date and tell us how many are coming.</p>
    <a class="btn btn-gold" href="reservation.html">Reserve a Table</a>
  </div>
</section>'''

# ---------------------------------------------------------------- pages
home = f'''<section class="hero">
  <div class="hero-text">
    <img class="hero-logo" src="assets/logo/logo-stacked-gold.svg" width="300" height="231" alt="The Royal Plate: Where Every Bite Tells a Story.">
    <h1>An Experience Beyond Taste.</h1>
    <p>A multi-cuisine dining room in the heart of Kolkata, serving Mughlai classics, dum biryani, Indian, Chinese and Continental favourites.</p>
    <div class="actions">
      <a class="btn btn-gold" href="menu.html">Explore Our Menu</a>
      <a class="btn btn-line" href="reservation.html">Reserve a Table</a>
    </div>
  </div>
  <div class="hero-photo"><div class="arch">{img('hero', 4/5, '(min-width: 900px) 46vw, 100vw', (600, 1000, 1500), eager=True)}</div></div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="arch">{img('room', 4/5, '(min-width: 860px) 40vw, 90vw')}</div>
    <div class="prose">
      <h2>Hospitality in the old royal manner</h2>
      <p class="lead">At The Royal Plate, a meal is meant to be lingered over. Our kitchen brings together the slow cooking of Mughal tradition and the easy, generous appetite of Kolkata.</p>
      <p>Spices are roasted and ground in small batches, rice is chosen for its fragrance, and every dum pot is given the time it needs.</p>
      <a class="text-link" href="about.html">Read our story</a>
    </div>
  </div>
</section>

{signatures()}

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>From our menu</h2><p>Indian, Mughlai, Chinese and Continental, with biryani and kebabs at the centre of it all.</p></div>
    <ul class="dishes">{''.join(dish(*d) for d in [MENU[0][2][0], MENU[1][2][2], MENU[2][2][2], MENU[4][2][2], MENU[5][2][1], MENU[6][2][0]])}</ul>
    <p class="center"><a class="btn btn-burgundy" href="menu.html">See the full menu</a></p>
  </div>
</section>

<section class="section tint">
  <div class="wrap">
    <div class="section-head"><h2>Inside The Royal Plate</h2><p><a class="text-link" href="gallery.html">View the whole gallery</a></p></div>
    <ul class="strip">{tiles([('room2','interior','Evening service',4/5), ('table','tables','A table set for an occasion',4/5), ('spread','food','A shared Indian spread',4/5), ('candle','tables','Candlelit dinner',4/5)])}</ul>
  </div>
</section>
{LIGHTBOX}
{CTA}'''

about = f'''{page_head('Our story', 'The Royal Plate was imagined as a place where Kolkata could celebrate: unhurried, gracious and generous with flavour.', 'candle')}
<section class="section">
  <div class="wrap split">
    <div class="prose">
      <h2>A restaurant built around the table</h2>
      <p class="lead">Kolkata has always loved to eat well. Nawabi kitchens left it biryani and chaap, its Chinese community gave it chilli chicken and noodles, and its old dining rooms taught it a taste for continental plates.</p>
      <p>Our menu gathers those threads in one room. You might begin with kebabs from the tandoor, share a handi of biryani, and end with warm gulab jamun. The Royal Plate is a demonstration concept, and its story is written to show how a real restaurant's story could be told.</p>
    </div>
    <div class="arch">{img('room', 4/5, '(min-width: 860px) 40vw, 90vw')}</div>
  </div>
</section>
<section class="section burgundy">
  <div class="wrap split">
    <div class="photo">{img('spices', 4/3, '(min-width: 860px) 45vw, 90vw')}</div>
    <div class="prose">
      <h2>Our culinary philosophy</h2>
      <p class="lead">Patience first, then restraint. A good gravy should taste of every spice in it and be ruled by none.</p>
      <p>We cook on dum, over charcoal and in hot woks, matching the method to the dish. Bases are made fresh each day, and nothing leaves the pass until it has been tasted.</p>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Quality you can taste</h2><p>What we ask of the ingredients before they reach the stove.</p></div>
    <dl class="values">
      <div><dt>Fragrant grain</dt><dd>Aged long-grain basmati for biryani, so each grain stays separate and carries the saffron.</dd></div>
      <div><dt>Whole spices</dt><dd>Cardamom, mace, cinnamon and clove roasted and ground in small batches.</dd></div>
      <div><dt>Daily produce</dt><dd>Vegetables, herbs and dairy brought in fresh each morning from trusted suppliers.</dd></div>
      <div><dt>Careful meat</dt><dd>Chicken and mutton chosen by cut, marinated overnight and cooked to order where the dish allows.</dd></div>
    </dl>
  </div>
</section>
<section class="section tint">
  <div class="wrap split">
    <div class="photo">{img('table', 4/3, '(min-width: 860px) 45vw, 90vw')}</div>
    <div class="prose">
      <h2>The dining experience</h2>
      <p class="lead">Soft light, well-spaced tables and service that notices without interrupting.</p>
      <p>Come as a couple or bring three generations. Tell us about birthdays, high chairs or spice preferences when you reserve, and the table can be readied for you.</p>
      <a class="btn btn-burgundy" href="reservation.html">Reserve a Table</a>
    </div>
  </div>
</section>'''

chips = '<button type="button" data-filter="all" aria-pressed="true">All</button>' + ''.join(
    f'<button type="button" data-filter="{i}" aria-pressed="false">{n}</button>' for i, n, _ in MENU)
cats = ''.join(f'''<section class="menu-cat" id="{i}" data-cat="{i}" aria-labelledby="{i}-h">
  <h2 id="{i}-h">{n}</h2>
  <ul class="dishes">{''.join(dish(*d) for d in ds)}</ul>
</section>''' for i, n, ds in MENU)
menu = f'''{page_head('Our menu', 'Twenty-eight plates across seven courses. All prices are in Indian rupees and are sample values for this demo.', 'spread')}
<div class="filters" hidden data-filters="#menu-list">
  <div class="wrap">
    <div class="chips" role="group" aria-label="Menu categories">{chips}</div>
    <label class="veg-toggle"><input type="checkbox" id="veg-only"> Vegetarian only</label>
  </div>
</div>
<div class="section menu-section">
  <div class="wrap" id="menu-list">
    <p class="key">{mark('veg')} Vegetarian {mark('non')} Non-vegetarian</p>
    <p class="sr" id="menu-status" role="status"></p>
    <p class="empty" id="menu-empty" hidden>There are no vegetarian dishes in this category. Turn off "Vegetarian only" or pick another category.</p>
    {cats}
    <p class="small">Photographs are representative stock images. Please tell your server about any allergies. Taxes extra as applicable (demo note).</p>
  </div>
</div>
{CTA}'''

gchips = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>'
    for k, v in [('all', 'All'), ('interior', 'Interior'), ('food', 'Food'), ('tables', 'Dining tables'), ('signature', 'Signature dishes')])
gallery = f'''{page_head('Gallery', 'The room, the tables and the plates. Select any photograph to view it larger.', 'room2')}
<div class="filters" hidden data-filters="#gallery-list">
  <div class="wrap"><div class="chips" role="group" aria-label="Gallery categories">{gchips}</div></div>
</div>
<div class="section">
  <div class="wrap">
    <ul class="masonry" id="gallery-list">{tiles(GALLERY)}</ul>
    <p class="small">Illustrative stock photography from Unsplash; it does not show a real premises. <a href="credits.html">Photo credits</a>.</p>
  </div>
</div>
{LIGHTBOX}
{CTA}'''

def field(id_, label, control, hint='', cls=''):
    h = f'<span class="hint" id="{id_}-hint">{hint}</span>' if hint else ''
    return f'<div class="field {cls}"><label for="{id_}">{label}</label>{control}{h}<span class="error" id="{id_}-error"></span></div>'

guests = '<option value="">Select guests</option>' + ''.join(
    f'<option value="{n}">{n} {"guest" if n == 1 else "guests"}</option>' for n in range(1, 21))
reservation = f'''{page_head('Reserve a table', 'Choose your date, time and party size. This demo form checks your details but does not make a real booking.', 'glasses')}
<section class="section">
  <div class="wrap form-grid">
    <div>
      <p class="demo-box"><strong>Demonstration form.</strong> Nothing you enter is sent or saved, and no table will be held.</p>
      <noscript><p class="demo-box">Please turn on JavaScript to try the reservation form.</p></noscript>
      <form id="reservation-form" novalidate method="dialog">
        <div class="error-summary" id="form-summary" role="alert" tabindex="-1" hidden></div>
        <div class="fields">
        {field('name', 'Your name', '<input id="name" name="name" type="text" autocomplete="name" maxlength="60" required>', cls='full')}
        {field('phone', 'Mobile number', '<input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="18" required>', '10 digits, with or without +91')}
        {field('guests', 'Number of guests', f'<select id="guests" name="guests" required>{guests}</select>', 'For more than 20, please call')}
        {field('date', 'Date', '<input id="date" name="date" type="date" required>', 'Up to 60 days ahead')}
        {field('time', 'Time', '<select id="time" name="time" required disabled><option value="">Choose a date first</option></select>', 'Kolkata time (IST)')}
        {field('requests', 'Special requests (optional)', '<textarea id="requests" name="requests" rows="4" maxlength="300"></textarea>', '<span id="count">0</span> of 300 characters', 'full')}
        </div>
        <button class="btn btn-burgundy" type="submit" disabled>Check my reservation</button>
      </form>
      <div class="confirm" id="confirmation" tabindex="-1" hidden>
        <img src="assets/logo/emblem-gold.svg" width="96" height="84" alt="">
        <h2>Demo complete: no table has been booked</h2>
        <p>Your details passed every check. This is a portfolio demonstration, so nothing was sent or saved and no restaurant will contact you.</p>
        <dl id="summary"></dl>
        <button class="btn btn-burgundy" type="button" id="again">Start another request</button>
      </div>
    </div>
    <aside class="aside"><h2>Opening hours</h2>{HOURS}<p>The last seating is one hour before closing.</p>
      <h2>Prefer to talk?</h2><p>+91 00000 00000<br><span class="demo-tag">Placeholder number</span></p>
      <a class="btn btn-wa" href="#" data-whatsapp>Message on WhatsApp</a></aside>
  </div>
</section>'''

contact = f'''{page_head('Contact us', 'Find our hours and ways to reach us. The address, phone number and email below are demonstration placeholders.', 'room3')}
<section class="section">
  <div class="wrap contact-grid">
    <div class="contact-list">
      <div><h2>Address</h2><address>{ADDRESS}</address></div>
      <div><h2>Phone</h2><p>+91 00000 00000<br><span class="demo-tag">Placeholder number</span></p></div>
      <div><h2>Email</h2><p>hello@theroyalplate.example<br><span class="demo-tag">Placeholder email</span></p></div>
      <div><h2>Opening hours</h2>{HOURS}</div>
      <div class="actions"><a class="btn btn-wa" href="#" data-whatsapp>Message on WhatsApp</a><a class="btn btn-burgundy" href="reservation.html">Reserve a Table</a></div>
    </div>
    <div class="map" id="map" role="region" aria-label="Map">
      <svg viewBox="0 0 600 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
        <g stroke="#d9ccb4" stroke-width="18" fill="none"><path d="M-20 140 620 90M-20 330 620 380M-20 520 620 480M120-20 170 620M410-20 360 620"/></g>
        <g stroke="#e5dbc7" stroke-width="7" fill="none"><path d="M-20 230 620 220M270-20 280 620M-20 430 620 435M520-20 500 620M40-20 60 620"/></g>
        <path fill="#501C29" d="M300 235c-34 0-58 25-58 57 0 42 58 98 58 98s58-56 58-98c0-32-24-57-58-57z"/><circle cx="300" cy="292" r="19" fill="#C9A45C"/>
      </svg>
      <p><strong>Google Maps placeholder</strong><br>A live map appears here once a real location is added.</p>
    </div>
  </div>
</section>
{CTA}'''

credit_items = ''.join(
    f'<li><a href="https://images.unsplash.com/photo-{i}" rel="noopener" target="_blank">{a}</a><span>{html.escape(alt)}</span></li>'
    for i, a, alt in P.values())
credits = f'''<section class="section"><div class="wrap narrow">
<h1>Photo credits</h1>
<p>Photographs are served from Unsplash and used under the <a href="https://unsplash.com/license" rel="noopener" target="_blank">Unsplash License</a>. Each name links to the image used. Fonts: Cormorant Garamond, Jost and Great Vibes, under the SIL Open Font License.</p>
<ul class="credits">{credit_items}</ul></div></section>'''

page('index.html', 'The Royal Plate | Premium Multi-Cuisine Restaurant in Kolkata (Demo)',
     'Demo website for The Royal Plate, a fictional Kolkata restaurant serving Mughlai, biryani, kebabs, Indian, Chinese and Continental food.', home)
page('about.html', 'Our Story | The Royal Plate, Kolkata (Demo)',
     'The culinary philosophy, ingredients and dining experience of The Royal Plate, a fictional restaurant concept in Kolkata.', about)
page('menu.html', 'Menu and Prices in INR | The Royal Plate, Kolkata (Demo)',
     'Sample menu with starters, biryani, Mughlai specials, Chinese, mains, desserts and beverages, priced in rupees.', menu)
page('gallery.html', 'Gallery | The Royal Plate, Kolkata (Demo)',
     'Photographs of dining rooms, table settings, food and signature dishes for The Royal Plate demo restaurant.', gallery)
page('reservation.html', 'Reserve a Table | The Royal Plate, Kolkata (Demo)',
     'Try the demonstration table reservation form for The Royal Plate. No real booking is made.', reservation)
page('contact.html', 'Contact and Opening Hours | The Royal Plate, Kolkata (Demo)',
     'Demo address, placeholder phone and email, opening hours, map and WhatsApp button for The Royal Plate.', contact)
page('credits.html', 'Photo Credits | The Royal Plate (Demo)', 'Image and font credits for The Royal Plate demo website.', credits)
# GitHub Pages serves 404.html at any depth, so it is fully self-contained (no relative files).
emblem = open(os.path.join(ROOT, 'assets', 'logo', 'emblem-gold.svg'), encoding='utf-8').read().replace(
    'width="200" height="174"', 'width="160" height="139"')
open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Page Not Found | The Royal Plate (Demo)</title>
<meta name="description" content="The requested page could not be found.">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;text-align:center;background:#501C29;color:#F8F3EA;font:1.1rem/1.6 Georgia,serif;padding:1.5rem;box-sizing:border-box}}svg{{margin:auto}}h1{{font-weight:400}}a{{display:inline-block;padding:.8rem 1.6rem;background:#C9A45C;color:#1C1918;text-decoration:none}}</style></head>
<body><main>{emblem}<h1>This page is off the menu</h1><p>The address may be mistyped, or the page has moved.</p>
<p><a id="home" href="/">Back to The Royal Plate</a></p></main>
<script>/* project sites on github.io live under /repository-name/ */
var first = location.pathname.split("/")[1];
if (location.hostname.endsWith("github.io") && first && first.indexOf(".") < 0) document.getElementById("home").href = "/" + first + "/";</script>
</body></html>
''')
print('Built 8 pages.')
