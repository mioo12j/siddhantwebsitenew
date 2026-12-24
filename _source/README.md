# How the site is made

The pages are plain HTML, CSS and JavaScript. Nothing in this folder is needed to serve them; it is here so that every picture and page can be made again.

- `pop-up/` is the paper book. It is modelled in Blender (Python, `bpy`) and rendered to transparent pictures, which `assets/site.js` plays as you scroll. `scene.py` is Volume One, `books.py` the four real books, `solo.py` and `solo2.py` the single objects, `gale_*.py` and `folk.py` the paper soldiers and places of Guardians in the Gale, `rw.py` the RescueWeaver robot, `postbox.py` the post box on the contact page. `lib.py`, `book.py`, `parts.py` and `shapes.py` are the paper, hinges and small parts they share.
- `puppets/` is the shadow theatre of Between the Two Armies: jointed paper figures and the cut-paper portraits.
- `robot/` is the live 3D model on the RescueWeaver page.
- `pages/` holds the page templates and their words. `home.py` builds the homepage, `books.py` the four book pages, `pages.py` the contact and RescueWeaver pages, `light.py` the legal pages and the 404 page.
- `tools/` encodes the pictures, cuts the fonts down to the letters in use, takes the test photographs and checks the pages: `legible.js` for words that leave their shape or fade into what is behind them, `ink.js` for letters that touch the line below, `axe.js` for accessibility, `weigh.js` for speed and `seo_audit.py` for search engines.

A new letter goes into `pages/letters.json`; run `home.py` and it appears on the homepage in its place.

The paper figures start from the MakeHuman base body, which its makers have placed in the public domain (CC0). The typefaces are open (SIL Open Font License, in `assets/fonts/OFL.txt`).
