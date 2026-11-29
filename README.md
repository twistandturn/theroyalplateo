# The Royal Plate: restaurant website demo

A responsive multi-page website for a **fictional** Kolkata restaurant, built with HTML5, CSS3 and plain JavaScript. No framework, no dependencies to install.

All business details (name, address, phone, email, hours, menu, prices) are demo content.

## Project structure

```
royal-plate/
├── index.html          Home
├── about.html          Our story
├── menu.html           28 dishes, 7 categories, vegetarian filter
├── gallery.html        Filterable gallery with photo viewer
├── reservation.html    Validated demo booking form
├── contact.html        Address, hours, map placeholder, WhatsApp
├── credits.html        Photo and font credits
├── 404.html            Not-found page
├── .nojekyll           Tells GitHub Pages to serve files as they are
├── assets/
│   ├── css/styles.css
│   ├── js/config.js    WhatsApp number and map link
│   ├── js/main.js      Menu, filters, photo viewer, form
│   ├── logo/           SVG logo set, favicon, social image
│   └── fonts/          Self-hosted fonts and their licences
└── tools/
    ├── build.py         Rebuilds the pages from shared parts
    ├── check_images.py  Checks that every photo loads
    └── make_logo.py     Regenerates the SVG logos
```

## Run it on your computer

1. Unzip the folder.
2. Double-click `index.html`. An internet connection is needed for the photos.

For a local server (closer to real hosting), open a terminal in the folder and run:

```
python3 -m http.server 8000
```

(on Windows: `py -m http.server 8000`), then visit <http://localhost:8000>.

**Before showing it to anyone**, run `python3 tools/check_images.py`, then look through the Menu and Gallery pages to confirm each photo suits its caption.

## Publish with GitHub Pages

1. Sign in at github.com and create a **public** repository, for example `royal-plate`.
2. Upload the **contents** of this folder, so that `index.html` is at the top level of the repository.
   - Browser: *Add file → Upload files*, drag everything in, then *Commit changes*.
   - Or with git:
     ```
     git init
     git add .
     git commit -m "The Royal Plate website"
     git branch -M main
     git remote add origin https://github.com/YOUR-USERNAME/royal-plate.git
     git push -u origin main
     ```
3. Open *Settings → Pages*.
4. Under *Build and deployment*, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, and save.
5. After a few minutes the site is at `https://YOUR-USERNAME.github.io/royal-plate/`.

For link previews on WhatsApp and social media, change the `og:image` line in `tools/build.py` to the full address (`https://YOUR-USERNAME.github.io/royal-plate/assets/logo/og-image.png`) and rebuild.

## Editing

Menu items, prices, text, header and footer live in `tools/build.py`. Edit it, then run `python3 tools/build.py`. This **overwrites the HTML files**, so make page changes there rather than in the HTML.

## Adapting it for a real client

- Replace the name, address, phone, email and hours, and remove the demo notes.
- Set `whatsappNumber` and `mapEmbedUrl` in `assets/js/config.js`.
- Replace stock photos with the restaurant's own (put them in `assets/images/` and update `img()` and `url()` in `build.py`).
- The reservation form sends nothing. Connect it to a booking service or your own server, validate again on the server, and add a privacy notice.
- Reservation hours are also set in `assets/js/main.js` (`slots`). Update them with the displayed hours.
- Confirm vegetarian marks, allergen and tax wording with the owner.

## Logo files

| File | Use |
|---|---|
| `logo-stacked-gold.svg` | Dark backgrounds |
| `logo-stacked-burgundy.svg` | Light backgrounds |
| `logo-stacked-on-burgundy.svg` | With its own burgundy background |
| `logo-horizontal-dark-bg.svg` / `-light-bg.svg` | Wide layouts, with tagline |
| `logo-header-dark-bg.svg` | Website header |
| `emblem-gold.svg`, `favicon.svg` | Emblem and browser icon |

Lettering is converted to vector shapes, so no font is needed to display the logos.

## Credits

Photos: Unsplash, under the [Unsplash License](https://unsplash.com/license) (see `credits.html`). Fonts: Cormorant Garamond, Jost and Great Vibes, SIL Open Font License.
