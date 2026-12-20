# Nano Papers — quiz game

A Duolingo-style quiz for the 24 Nanoscience & Technology assignment papers.
124 recall questions in 7 units (Nano basics, Medicine, Iron oxide, Platinum energy,
Manufacturing, Clean water, Data storage), 7 match-the-paper sets, arcade modes, and an
Exam map that shows readiness for each of the 24 papers.

## Hosting
`index.html` is the whole app: one static file, no server code. Upload it anywhere that
serves static files, for example:
- **GitHub Pages:** put `index.html` in a repo, then Settings → Pages → deploy from branch.
- **Netlify:** drag the folder onto app.netlify.com/drop.
- **Firebase Hosting:** `firebase init hosting`, copy `index.html` into `public/`, `firebase deploy`.

Each person's progress is saved in their own browser (localStorage key `nanoPapers24.v1`).

## Editing
`source/content.json` holds every question; `source/make_content.py` generates it.
Rebuild with the gamify-duo skill: `validate.js content.json`, then `build.py content.json index.html`.
Keep `config.key` and the concept ids unchanged when updating, or saved progress resets.
