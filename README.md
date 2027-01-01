# Bleeding Ink — poems by Durga Sankar Pedagopu

Live at https://durga.pedagopu.com

To add or edit a poem: edit `poems.py`, then run `python3 build.py`. Never edit `index.html`, `about.html` or `poems/*.html` by hand, because the build writes them.

- `INK` in `build.py`: which ink bottle (subject) each poem belongs to.
- `paintings.js`: one ink-wash painting per poem, by its address name. A new poem without one gets a simple landscape until its own is drawn.
- `templates/home.tpl`: the home page: pen, ink bottles, lantern, and the one ink river with its boat and fish.
- `paint.css`: ink colours by subject, shared by all pages. `style.css`: poem and About pages.
- `handwritten.py`: notebook pages. `ratings.py`: poem profiles.

Instagram pictures: after adding or editing a poem, run `python3 insta.py <slug>` and then `python3 build.py`. They always carry the whole poem.
