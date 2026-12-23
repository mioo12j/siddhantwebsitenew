# How the site is made

The pages are plain HTML, CSS and JavaScript. Nothing here is needed to serve them.

- `pop-up/` is the paper book. It is modelled in Blender (Python, `bpy`) and rendered to transparent pictures, which `assets/site.js` plays as you scroll. `scene.py` is Volume One, `books.py` the four real books, `solo.py` the single objects, `rover.py` the robot dog.
- `pages/` holds the homepage template and the letters. `home.py` puts them together into `index.html`.
- `tools/` encodes the pictures, makes the font subsets and takes screenshots.
