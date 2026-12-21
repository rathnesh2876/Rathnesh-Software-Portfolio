# Portfolio

## Run
    python build.py
Output: `site/` folder. Python 3.8+ மட்டும் போதும், வேற install எதுவும் வேண்டாம்.

## Content மாத்த
`content.py` edit பண்ணு → save → `python build.py` → browser refresh.

## Images மாத்த
1. புது image-ஐ `images/` folder-ல போடு.
2. அதே பழைய பெயர் வச்சா (உதா. `profile.jpg`) code மாத்த வேண்டாம். புது பெயர் வச்சா `content.py`-ல அந்த பெயரை மாத்து.
3. `python build.py` run பண்ணு. பழைய image தெரிஞ்சா Ctrl+F5.

## Resume / certificate மாத்த
- Resume: `files/Rathnesh_CV.pdf`-ஐ replace பண்ணு.
- புது certificate: `files/abc.pdf` + `images/abc.jpg` போட்டு, `CERTIFICATES`-ல `("Title", "Issuer, year", "abc")` சேர்.

## GitHub Pages
`site/` folder-க்கு **உள்ள** இருக்கிற எல்லாத்தையும் `Portfolio` repo root-ல upload பண்ணி commit பண்ணு.

## Files எது எதுக்கு
- `content.py` : text, projects, photo பெயர்கள்
- `build.py` : HTML pages உருவாக்கும்
- `style.css` / `script.js` : main design, 3D tilt
- `papers.css` / `papers.js` : project papers background, opening animation
- Logo photo = `profile.jpg`, Home பெரிய photo = `portrait.jpg`
